import requests
from bs4 import BeautifulSoup
import time
import os
import json

# ---------------- CONFIG ----------------

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PDF_URL = f"{BASE}/public/cases/viewDocument"

OUTPUT_DIR = "output_lee"
RAW_DIR = os.path.join(OUTPUT_DIR, "raw_cases")
PDF_DIR = os.path.join(OUTPUT_DIR, "pdfs")

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)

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

# ---------------- PAYLOAD (LOCKED) ----------------

def build_payload(page):
    return {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",
        "filterBalanceType": "surplusWithoutPendingClaim"
    }

# ---------------- WARMUP ----------------

def warmup():
    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "0",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",
        "filterBalanceType": "surplusWithoutPendingClaim"
    })

    time.sleep(1)

# ---------------- HELPERS ----------------

def fetch_details(case_id):
    res = session.post(
        DETAILS_URL,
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

    parties = []

    for r in rows:
        tds = r.find_all("td")
        if len(tds) < 7:
            continue

        name = tds[0].get("title") or tds[0].get_text(strip=True)

        parties.append({
            "name": name,
            "role": tds[1].get_text(strip=True),
            "street": tds[2].get_text(strip=True),
            "city": tds[3].get_text(strip=True),
            "state": tds[4].get_text(strip=True),
            "zip": tds[5].get_text(strip=True)
        })

    return parties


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

        name = tds[0].get_text(" ", strip=True)

        btn = r.find("button")
        if not btn:
            continue

        doc_id = btn.get("data-documentid")

        if doc_id:
            docs.append({
                "id": doc_id,
                "name": name
            })

    return docs


def download_pdf(case_number, doc_id, doc_name):
    res = session.post(
        PDF_URL,
        headers=HEADERS,
        data={
            "documentId": doc_id,
            "isPublic": "1"
        }
    )

    if res.status_code == 200 and "pdf" in res.headers.get("Content-Type", "").lower():
        folder = os.path.join(PDF_DIR, case_number)
        os.makedirs(folder, exist_ok=True)

        safe = doc_name.replace("/", "_").replace(" ", "_")[:50]
        path = os.path.join(folder, f"{safe}.pdf")

        with open(path, "wb") as f:
            f.write(res.content)

        print(f"📄 Saved: {case_number} -> {safe}.pdf")

# ---------------- MAIN ----------------

def scrape():
    print("🔌 Starting session...")
    warmup()

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = build_payload(page)
        res = session.post(LIST_URL, headers=HEADERS, data=payload)

        print("Status:", res.status_code)

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        print("ROWS:", len(rows))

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

            case_data = {
                "case_id": case_id,
                "case_number": case_number,
                "filed_date": cols[3],
                "parcel": cols[5],
                "sale_date": cols[6],
                "surplus": cols[7],
                "parties": [],
                "documents": []
            }

            # DETAILS
            case_data["parties"] = fetch_details(case_id)

            # DOCUMENTS
            docs = fetch_documents(case_id)
            case_data["documents"] = docs

            # DOWNLOAD PDFs
            for doc in docs:
                download_pdf(case_number, doc["id"], doc["name"])

            # SAVE JSON
            with open(os.path.join(RAW_DIR, f"{case_number}.json"), "w") as f:
                json.dump(case_data, f, indent=2)

        page += 1
        time.sleep(1.2)

# ---------------- RUN ----------------

if __name__ == "__main__":
    scrape()