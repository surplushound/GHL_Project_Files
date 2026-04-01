import requests
from bs4 import BeautifulSoup
import time
import os
import csv
import re

# ---------------- CONFIG ---------------- #

BASE = "https://brevard.realtdm.com"

LIST_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"
DETAIL_URL = f"{BASE}/public/cases/dspCaseDetail"

BASE_RESULTS_DIR = r"D:\share\Automated_Scraping_Workflows\GHL_Project_Files\scraper_scripts\BREVARD_COUNTY COMPLETE RESULTS_1"
CSV_DIR = os.path.join(BASE_RESULTS_DIR, "csv")
CSV_PATH = os.path.join(CSV_DIR, "brevard_direct_results.csv")

os.makedirs(BASE_RESULTS_DIR, exist_ok=True)
os.makedirs(CSV_DIR, exist_ok=True)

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

AUCTION_DATES = [
    "1/15/2026",
]

MIN_SURPLUS = 25000

session = requests.Session()


# ---------------- HELPERS ---------------- #

def parse_money(val: str) -> float:
    if not val:
        return 0.0
    try:
        cleaned = val.replace("$", "").replace(",", "").strip()
        return float(cleaned)
    except Exception:
        return 0.0


def is_real_person(name: str) -> bool:
    bad = [
        "llc", "l.l.c", "inc", "inc.", "corp", "corp.", "corporation",
        "bank", "trust", "company", "co.", "hoa", "association",
        "assn", "estate of", "custodian", "church", "credit union"
    ]
    lowered = name.lower()
    return not any(b in lowered for b in bad)


def has_surplus_letter(docs) -> bool:
    for d in docs:
        if "surplus" in d["name"].lower():
            return True
    return False


def split_name_address(text: str):
    text = (
        text.replace("DEFENDANT:", "")
        .replace("PLAINTIFF:", "")
        .replace("\xa0", " ")
        .strip()
    )

    text = re.sub(r"\s+", " ", text)

    zip_match = re.search(r"\b(\d{5})(?:-\d{4})?\b", text)
    zip_code = zip_match.group(1) if zip_match else ""

    state_match = re.search(r"\b([A-Z]{2})\b(?=\s+\d{5}(?:-\d{4})?\b)", text)
    state = state_match.group(1) if state_match else ""

    parts = [p.strip() for p in text.split(",") if p.strip()]

    name = ""
    street = ""
    city = ""

    if len(parts) >= 4:
        name = parts[0]
        street = parts[1]
        city = parts[2]
    elif len(parts) == 3:
        name = parts[0]
        street = parts[1]
        city = parts[2].replace(f"{state} {zip_code}", "").strip(", ").strip()
    elif len(parts) == 2:
        name = parts[0]
        street = parts[1]
    elif len(parts) == 1:
        name = parts[0]

    if city and state:
        city = re.sub(rf"\b{re.escape(state)}\b.*$", "", city).strip(", ").strip()

    return name.strip(), street.strip(), city.strip(), state.strip(), zip_code.strip()


def format_date_folder(date_str: str) -> str:
    parts = date_str.split("/")
    if len(parts) == 3:
        month = parts[0].zfill(2)
        day = parts[1].zfill(2)
        year = parts[2]
        return f"{month}-{day}-{year}"
    return date_str.replace("/", "-")


# ---------------- SESSION ---------------- #

def warmup():
    print("🔄 Warming session...")

    r1 = session.get(BASE, headers=HEADERS, timeout=30)
    print("BASE:", r1.status_code)
    time.sleep(0.5)

    r2 = session.get(LIST_URL, headers=HEADERS, timeout=30)
    print("LIST:", r2.status_code)
    time.sleep(0.5)

    r3 = session.post(
        LIST_URL,
        headers=HEADERS,
        data={
            "filterPageNumber": "1",
            "filterCasesPerPage": "100",
            "filterFiltered": "0",
            "isPublic": "1",
        },
        timeout=30
    )
    print("WARM POST:", r3.status_code)
    print("✅ Cookies:", session.cookies.get_dict())
    time.sleep(0.5)


# ---------------- FETCHERS ---------------- #

def get_cases(page: int, target_date: str):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterPropAddress": "",
        "filterMinimumBidAmount": "",
        "filterParties": "",
        "filterAddress": "",
        "filterState": "",
        "filterZipCode": "",
        "filterOpeningBid": "",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": target_date,
        "filterSaleDateStop": target_date,
    }

    print("PAYLOAD:", payload)

    res = session.post(LIST_URL, headers=HEADERS, data=payload, timeout=30)
    print("STATUS:", res.status_code)

    if res.status_code != 200:
        print(f"❌ Failed page {page}")
        return []

    html_path = os.path.join(CSV_DIR, "brevard_page_debug.html")
    with open(html_path, "w", encoding="utf-8", errors="ignore") as f:
        f.write(res.text)
    print("DEBUG HTML SAVED:", html_path)

    soup = BeautifulSoup(res.text, "html.parser")

    rows = soup.select("tr.load-case")
    print("ROWS FOUND (tr.load-case):", len(rows))

    if not rows:
        fallback_rows = soup.select("table tr")
        print("ROWS FOUND (table tr):", len(fallback_rows))

        text_preview = soup.get_text(" ", strip=True)
        print("TEXT PREVIEW:", text_preview[:1200])

        for i, row in enumerate(fallback_rows[:10], 1):
            cells = [td.get_text(" ", strip=True) for td in row.find_all(["td", "th"])]
            print(f"ROW {i}:", cells)

        return fallback_rows

    return rows


def get_documents(case_id: str):
    res = session.post(
        DOCS_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1",
            "pageSize": "100",
        },
        timeout=30
    )

    docs = []

    if res.status_code != 200:
        return docs

    soup = BeautifulSoup(res.text, "html.parser")

    for row in soup.select("table tr"):
        btn = row.find("button")
        if not btn:
            continue

        doc_id = btn.get("data-documentid")
        name = row.get_text(strip=True)

        if doc_id and name:
            docs.append({
                "id": doc_id,
                "name": name
            })

    return docs


def get_parties(case_id: str):
    res = session.post(
        PARTIES_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1",
        },
        timeout=30
    )

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return [
        r.get_text(" ", strip=True)
        for r in soup.select("table tr")
        if r.get_text(strip=True)
    ]


def get_case_details(case_id: str):
    res = session.post(
        DETAIL_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1"
        },
        timeout=30
    )

    if res.status_code != 200:
        return 0.0

    soup = BeautifulSoup(res.text, "html.parser")
    tds = soup.find_all("td")

    minimum_bid = 0.0

    for i in range(len(tds)):
        label = tds[i].get_text(strip=True).lower()
        if "opening bid" in label and i + 1 < len(tds):
            minimum_bid = parse_money(tds[i + 1].get_text(strip=True))
            break

    return minimum_bid


def download_pdf(case_number: str, doc: dict, case_dir: str):
    if "surplus" not in doc["name"].lower():
        return False

    payload = {
        "documentID": doc["id"],
        "caseLogID": doc["id"],
        "type": "CASE_LOG",
        "isPublic": "1"
    }

    res = session.post(DOC_LINK_URL, headers=HEADERS, data=payload, timeout=30)

    if res.status_code != 200:
        return False

    try:
        link = res.json().get("DATA", {}).get("DOCUMENTLINK")
        if not link:
            return False

        pdf = session.get(link, timeout=60)
        if pdf.status_code != 200:
            return False

        filename = "Surplus_Letter.pdf"
        path = os.path.join(case_dir, filename)

        with open(path, "wb") as f:
            f.write(pdf.content)

        print(f"📄 Saved: {path}")
        return True

    except Exception as e:
        print("PDF download error:", e)
        return False


# ---------------- MAIN ---------------- #

def run():
    warmup()

    results = []
    seen = set()

    total_rows_seen = 0
    total_rows_over_25k = 0
    total_missing_docs = 0
    total_non_person = 0

    for target_date in AUCTION_DATES:
        print(f"\n### AUCTION DATE: {target_date} ###")

        date_folder = format_date_folder(target_date)
        date_output_dir = os.path.join(BASE_RESULTS_DIR, date_folder)
        os.makedirs(date_output_dir, exist_ok=True)

        page = 1

        while True:
            print(f"--- Page {page} ---")
            rows = get_cases(page, target_date)

            if not rows:
                print("No rows found — moving to next auction date")
                break

            page_had_qualifying_shape = False

            for row in rows:
                try:
                    total_rows_seen += 1

                    cells = row.find_all("td")
                    if len(cells) < 8:
                        continue

                    page_had_qualifying_shape = True

                    print("DEBUG CELL COUNT:", len(cells))
                    print("DEBUG CELLS:", [c.get_text(" ", strip=True) for c in cells])

                    case_number = cells[2].get_text(strip=True)
                    parcel = cells[5].get_text(strip=True)
                    sale_date = cells[6].get_text(strip=True)
                    surplus = parse_money(cells[7].get_text(strip=True))

                    case_id = row.get("data-caseid") or row.get("data-case-id") or ""

                    if not case_number or not case_id:
                        continue

                    if surplus < MIN_SURPLUS:
                        continue

                    total_rows_over_25k += 1

                    docs = get_documents(case_id)
                    if not has_surplus_letter(docs):
                        total_missing_docs += 1
                        print(f"⏭️  {case_number}: no surplus letter docs")
                        continue

                    parties = get_parties(case_id)

                    owner = ""
                    street = ""
                    city = ""
                    state = ""
                    zip_code = ""

                    for p in parties:
                        if "defendant" not in p.lower():
                            continue

                        parsed_name, parsed_street, parsed_city, parsed_state, parsed_zip = split_name_address(p)

                        if parsed_name and is_real_person(parsed_name):
                            owner = parsed_name
                            street = parsed_street
                            city = parsed_city
                            state = parsed_state
                            zip_code = parsed_zip
                            break

                    if not owner:
                        total_non_person += 1
                        print(f"⏭️  {case_number}: no qualifying real-person defendant")
                        continue

                    key = (case_number, owner)
                    if key in seen:
                        continue
                    seen.add(key)

                    minimum_bid = get_case_details(case_id)

                    case_dir = os.path.join(date_output_dir, case_number)
                    os.makedirs(case_dir, exist_ok=True)

                    saved_pdf = False
                    for doc in docs:
                        if "surplus" in doc["name"].lower():
                            saved_pdf = download_pdf(case_number, doc, case_dir) or saved_pdf

                    results.append({
                        "case_number": case_number,
                        "case_id": case_id,
                        "owner": owner,
                        "street": street,
                        "city": city,
                        "state": state,
                        "zip": zip_code,
                        "parcel": parcel,
                        "sale_date": sale_date,
                        "surplus": surplus,
                        "MinimumBidAmount": minimum_bid
                    })

                    print(
                        f"✅ {case_number} | {owner} | "
                        f"sale={sale_date} | surplus=${surplus:,.2f} | "
                        f"min_bid=${minimum_bid:,.2f} | pdf={'Y' if saved_pdf else 'N'}"
                    )

                except Exception as e:
                    print("⚠️ Row error:", e)

            if not page_had_qualifying_shape:
                print("No qualifying row shape found on page — moving to next auction date")
                break

            page += 1
            time.sleep(1)

    if results:
        fieldnames = [
            "case_number",
            "case_id",
            "owner",
            "street",
            "city",
            "state",
            "zip",
            "parcel",
            "sale_date",
            "surplus",
            "MinimumBidAmount",
        ]

        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)

        print(f"\n✅ CSV saved: {CSV_PATH}")
        print(f"✅ Saved {len(results)} qualifying rows")
    else:
        print("\n⚠️ No qualifying rows saved")
        print(f"   rows seen: {total_rows_seen}")
        print(f"   rows >= 25k: {total_rows_over_25k}")
        print(f"   removed for missing surplus docs: {total_missing_docs}")
        print(f"   removed for no real-person defendant: {total_non_person}")


if __name__ == "__main__":
    run() Then I'm looking at some other things here. Umm.