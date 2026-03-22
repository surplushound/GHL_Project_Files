import requests
from bs4 import BeautifulSoup
import time
import csv
import os
import json
import re

# ---------------- CONFIG ----------------

COUNTY = "lee"
BASE = f"https://{COUNTY}.realtdm.com"

LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PDF_URL = f"{BASE}/public/cases/viewDocument"

OUTPUT_DIR = f"output_{COUNTY}"
RAW_DIR = os.path.join(OUTPUT_DIR, "raw_cases")
PDF_DIR = os.path.join(OUTPUT_DIR, "pdfs")
EXPORT_DIR = os.path.join(OUTPUT_DIR, "exports")

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)
os.makedirs(EXPORT_DIR, exist_ok=True)

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}

# ---------------- HELPERS ----------------

def is_real_person(name):
    name = name.upper()
    bad = [
        "LLC","L L C","INC","CORP","COMPANY","CO",
        "BANK","TRUST","FBO","ESTATE","HOLDINGS",
        "GROUP","SERVICES","LLP","LP"
    ]
    if any(x in name for x in bad):
        return False
    if len(name.split()) < 2:
        return False
    return True


def normalize_name(name):
    name = name.upper()
    name = re.sub(r'[^A-Z ]', '', name)
    return re.sub(r'\s+', ' ', name).strip()


def normalize_street(street):
    street = street.upper()

    replacements = {
        "STREET": "ST", "ST.": "ST",
        "ROAD": "RD", "RD.": "RD",
        "DRIVE": "DR", "DR.": "DR",
        "AVENUE": "AVE", "AVE.": "AVE",
        "COURT": "CT", "CT.": "CT",
        "LANE": "LN", "LN.": "LN"
    }

    for k, v in replacements.items():
        street = street.replace(k, v)

    street = re.sub(r'[^A-Z0-9 ]', '', street)
    return re.sub(r'\s+', ' ', street).strip()

# ---------------- DOCUMENTS ----------------

def fetch_documents(case_id):
    res = session.post(
        DOCS_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1",
            "pageNumber": "1",
            "pageSize": "100"
        }
    )

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select("table.table-public tr")

    docs = []

    for r in rows:
        tds = r.find_all("td")
        if len(tds) < 4:
            continue

        doc_name = tds[0].get_text(" ", strip=True)

        btn = r.find("button")
        if not btn:
            continue

        doc_id = btn.get("data-documentid")

        if doc_id:
            docs.append({
                "id": doc_id,
                "name": doc_name
            })

    return docs


def download_pdf(case_number, doc):
    folder = os.path.join(PDF_DIR, case_number)
    os.makedirs(folder, exist_ok=True)

    safe_name = re.sub(r'[^A-Z0-9]+', '_', doc["name"].upper())[:50]

    res = session.post(
        PDF_URL,
        headers=HEADERS,
        data={
            "documentId": doc["id"],
            "isPublic": "1"
        }
    )

    if res.status_code == 200 and "pdf" in res.headers.get("Content-Type","").lower():
        path = os.path.join(folder, f"{safe_name}.pdf")

        with open(path, "wb") as f:
            f.write(res.content)

        print(f"📄 {case_number} -> {safe_name}.pdf")

# ---------------- SCRAPER ----------------

def scrape():
    print("🔌 Starting session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(1)
    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # warm-up
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "0",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplus_without_pending_claim",
        "filterSaleDateStart": "01/01/2026",
        "filterSaleDateStop": "12/31/2026"
    })

    time.sleep(1)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "sectionRouteCode": "",
            "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterBalanceType": "surplus_without_pending_claim",
            "filterSaleDateStart": "01/01/2026",
            "filterSaleDateStop": "12/31/2026"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print("Status:", res.status_code)

        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            print("✅ Done scraping")
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]
            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]

            print("📁 Case:", case_number)

            docs = fetch_documents(case_id)

            has_claim = any("CLAIM" in d["name"].upper() for d in docs)

            case_data = {
                "case_number": case_number,
                "filed_date": cols[3],
                "parcel": cols[5],
                "sale_date": cols[6],
                "surplus": cols[7],
                "has_claim": has_claim,
                "parties": []
            }

            if has_claim:
                print("⛔ Claim exists")
            else:
                for doc in docs:
                    download_pdf(case_number, doc)

            details = session.post(
                DETAILS_URL,
                headers=HEADERS,
                data={
                    "caseId": case_id,
                    "isPublic": "1",
                    "pageNumber": "1",
                    "pageSize": "100"
                }
            )

            if details.status_code != 200:
                continue

            soup_d = BeautifulSoup(details.text, "html.parser")
            party_rows = soup_d.select("table.table-public tr")

            for pr in party_rows:
                tds = pr.find_all("td")
                if len(tds) < 7:
                    continue

                name = tds[0].get("title") or tds[0].get_text(strip=True)

                case_data["parties"].append({
                    "name": name,
                    "role": tds[1].get_text(strip=True),
                    "street": tds[2].get_text(strip=True),
                    "city": tds[3].get_text(strip=True),
                    "state": tds[4].get_text(strip=True),
                    "zip": tds[5].get_text(strip=True)
                })

            with open(os.path.join(RAW_DIR, f"{case_number}.json"), "w") as f:
                json.dump(case_data, f, indent=2)

        page += 1
        time.sleep(1.2)

# ---------------- EXPORT (GROUPED + RANKED) ----------------

def export_grouped():
    path = os.path.join(EXPORT_DIR, "owners_ranked.csv")

    owners = {}

    for file in os.listdir(RAW_DIR):
        case = json.load(open(os.path.join(RAW_DIR, file)))

        try:
            amt = float(case["surplus"].replace("$","").replace(",",""))
        except:
            continue

        if amt < 25000:
            continue

        if case.get("has_claim"):
            continue

        for p in case["parties"]:
            if p["role"] != "OWNER":
                continue
            if not is_real_person(p["name"]):
                continue

            key = normalize_name(p["name"])

            if key not in owners:
                owners[key] = {
                    "name": p["name"],
                    "total": 0,
                    "cases": [],
                    "props": set()
                }

            owners[key]["total"] += amt
            owners[key]["cases"].append(case["case_number"])
            owners[key]["props"].add(
                normalize_street(p["street"]) + "_" + p["zip"]
            )

    sorted_owners = sorted(
        owners.values(),
        key=lambda x: (x["total"], len(x["cases"])),
        reverse=True
    )

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Owner",
            "Case Count",
            "Total Surplus",
            "Properties",
            "Cases"
        ])

        for o in sorted_owners:
            writer.writerow([
                o["name"],
                len(o["cases"]),
                round(o["total"], 2),
                len(o["props"]),
                ", ".join(o["cases"])
            ])

    print("✅ FINAL CSV READY")

# ---------------- RUN ----------------

if __name__ == "__main__":
    scrape()
    export_grouped()