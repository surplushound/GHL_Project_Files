import requests
import time
import os
import csv
import re
from bs4 import BeautifulSoup

# ---------------- CONFIG ---------------- #

BASE = "https://brevard.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/documents"
PARTIES_URL = f"{BASE}/public/cases/parties"
DOC_LINK_URL = f"{BASE}/public/documents/link"

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

AUCTION_DATES = ["2/10/26", "2/24/26", "3/24/26"]
MIN_SURPLUS = 25000

session = requests.Session()
results = []

# ---------------- HELPERS ---------------- #

def parse_money(val: str) -> float:
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0

def is_real_person(name: str) -> bool:
    bad = [
        "llc","inc","corp","bank","trust","company",
        "l.l.c","ltd","co.","association","hoa","corp.","inc."
    ]
    name = name.lower()
    return not any(b in name for b in bad)

def has_surplus_letter(docs):
    for d in docs:
        if "surplus" in d["name"].lower():
            return True
    return False

def split_name_address(text):
    text = text.replace("DEFENDANT:", "").replace("PLAINTIFF:", "").strip()

    zip_match = re.search(r"\b\d{5}\b", text)
    zip_code = zip_match.group(0) if zip_match else ""

    state_match = re.search(r"\b[A-Z]{2}\b(?=\s*\d{5})", text)
    state = state_match.group(0) if state_match else ""

    parts = [p.strip() for p in text.split(",")]

    name = parts[0] if parts else ""
    street = parts[1] if len(parts) > 1 else ""
    city = parts[2] if len(parts) > 2 else ""

    return name, street, city, state, zip_code

# ---------------- SESSION ---------------- #

def warmup():
    print("🔄 Warming session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(0.5)

    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    print("✅ Cookies:", session.cookies.get_dict())

# ---------------- FETCHERS ---------------- #

def get_cases(page: int, TARGET_DATE: str):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    print("STATUS:", res.status_code)

    if res.status_code != 200:
        print("❌ Failed page", page)
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select("tr.load-case")

    print("ROWS FOUND:", len(rows))
    return rows

def get_documents(case_id: str):
    res = session.post(DOCS_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1",
        "pageSize": "100"
    })

    docs = []

    if res.status_code == 200:
        soup = BeautifulSoup(res.text, "html.parser")

        for row in soup.select("table tr"):
            btn = row.find("button")
            if not btn:
                continue

            doc_id = btn.get("data-documentid")
            name = row.get_text(strip=True)

            if doc_id:
                docs.append({"id": doc_id, "name": name})

    return docs

def get_parties(case_id: str):
    res = session.post(PARTIES_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1"
    })

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return [r.get_text(strip=True) for r in soup.select("table tr") if r.get_text(strip=True)]

def download_pdf(case_number, doc, case_dir):
    payload = {
        "documentID": doc["id"],
        "caseLogID": doc["id"],
        "type": "CASE_LOG",
        "isPublic": "1"
    }

    res = session.post(DOC_LINK_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return

    try:
        link = res.json().get("DATA", {}).get("DOCUMENTLINK")
        if not link:
            return

        filename = doc["name"].replace(" ", "_").replace("/", "_") + ".pdf"
        path = os.path.join(case_dir, filename)

        pdf = session.get(link)

        with open(path, "wb") as f:
            f.write(pdf.content)

        print(f"📄 Saved: {filename}")

    except:
        pass

# ---------------- MAIN ---------------- #

warmup()

for TARGET_DATE in AUCTION_DATES:
    print(f"\n### AUCTION DATE: {TARGET_DATE} ###")

    page = 1

    while True:
        print(f"--- Page {page} ---")

        rows = get_cases(page, TARGET_DATE)

        if not rows:
            print("No rows found — moving to next auction date")
            break

        for row in rows:
            cols = row.find_all("td")

            case_number = cols[1].text.strip()
            case_id = row.get("data-caseid")
            parcel = cols[2].text.strip()
            sale_date = cols[3].text.strip()
            surplus_text = cols[5].text.strip()

            surplus = parse_money(surplus_text)

            if surplus < MIN_SURPLUS:
                continue

            docs = get_documents(case_id)

            if not has_surplus_letter(docs):
                continue

            parties = get_parties(case_id)

            owner = ""
            for p in parties:
                if "defendant" in p.lower():
                    owner = p
                    break

            if not owner:
                continue

            name, street, city, state, zip_code = split_name_address(owner)

            if not is_real_person(name):
                continue

            case_dir = os.path.join("cases", case_number)
            os.makedirs(case_dir, exist_ok=True)

            for doc in docs:
                if "surplus" in doc["name"].lower():
                    download_pdf(case_number, doc, case_dir)

            results.append({
                "case_number": case_number,
                "case_id": case_id,
                "owner": name,
                "street": street,
                "city": city,
                "state": state,
                "zip": zip_code,
                "parcel": parcel,
                "sale_date": sale_date,
                "surplus": surplus
            })

            print(f"✅ {case_number} | ${surplus:,.2f}")

        page += 1

# ---------------- CSV ---------------- #

if results:
    os.makedirs("csv", exist_ok=True)

    with open("csv/final_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ Saved {len(results)} records to CSV")
else:
    print("⚠️ No results collected — check filters")