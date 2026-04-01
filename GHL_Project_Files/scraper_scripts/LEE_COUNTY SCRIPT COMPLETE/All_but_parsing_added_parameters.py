# file: lee_full_pipeline.py

import requests
from bs4 import BeautifulSoup
import time
import os
import json
import csv

BASE = "https://lee.realtdm.com"

LIST_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"

OUTPUT_DIR = "output_lee"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CSV_PATH = "lee_cases.csv"

session = requests.Session()

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE   
    "User-Agent":"Mozilla/5.0", 
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

TARGET_START_DATE = "02/10/2026"
TARGET_END_DATE = "03/27/2026"
MIN_SURPLUS = 25000


# ---------------- HELPERS ---------------- #

def parse_money(val: str) -> float:
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def is_real_person(name: str) -> bool:
    bad = ["llc", "inc", "corp", "bank", "trust", "company", "hoa"]
    name = name.lower()
    return not any(b in name for b in bad)


def has_surplus_letter(docs):
    for d in docs:
        if "surplus letter" in d["name"].lower():
            return True
    return False


# ---------------- SESSION ---------------- #

def warmup():
    print("🔄 Warming session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(0.5)

    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    print("✅ Cookies:", session.cookies.get_dict())


# ---------------- FETCHERS ---------------- #

def get_cases(page: int):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "20",      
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
        "filterBalanceType": "surplusWithoutPendingClaim",
        "filterSaleDateStart": "02/10/2026", 
        "filterSaleDateStop": "03/27/2026",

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

def process_date(date_str):
    global TARGET_DATE
    TARGET_DATE = date_str

    print(f"\n### DATE: {date_str} ###")

    page = 1
    found = False

    while True:
        print(f"--- Page {page} ---")

        rows = get_cases(page)

        if not rows:
            if page == 1:
                print("No rows found — moving to next date")
            break

        print(f"ROWS FOUND: {len(rows)}")
        found = True

        for row in rows:
            try:
                case_number = row.get("data-case-number")
                cells = row.find_all("td")

                surplus = parse_money(cells[5].text)

                if surplus < MIN_SURPLUS:
                    continue

                print(f"✅ CASE: {case_number} | ${surplus:,.2f}")

                docs = get_case_detail(case_number)
                print(f"   📎 DOCS FOUND: {len(docs)}")

                for doc in docs:
                    name = doc.text.lower()

                    if "surplus" in name:
                        download_pdf(case_number, doc)

            except Exception as e:
                print("⚠️ Row error:", e)

        page += 1

    return found


# ==============================
# DATE LOOP (UNCHANGED STYLE)
# ==============================
def run_range(start, end):
    current = start
    any_found = False

    while current <= end:
        date_str = current.strftime("%m/%d/%Y")

        if process_date(date_str):
            any_found = True

        current += timedelta(days=1)

    if not any_found:
        print("⚠️ No results collected — check filters")


# ==============================
# RUN
# ==============================
if __name__ == "__main__":
    warmup()

    start = datetime(2026, 2, 10)
    end = datetime(2026, 3, 27)

    run_range(start, end)