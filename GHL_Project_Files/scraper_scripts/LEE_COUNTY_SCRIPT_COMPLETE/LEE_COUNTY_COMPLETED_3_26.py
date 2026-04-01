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
    "Origin": BASE,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000


# ---------------- HELPERS ---------------- #

def parse_money(val: str) -> float:
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def is_real_person(name: str) -> bool:
    bad = ["llc", "inc", "corp", "bank", "trust", "company"]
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
        "filterCasesPerPage": "1",
        "filterFiltered": "1",
        "isPublic": "1"
    })

    print("✅ Cookies:", session.cookies.get_dict())


# ---------------- FETCHERS ---------------- #

def get_cases(page: int):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "1",        "filterFiltered": "1",
        "isPublic": "1",
        "filterBalanceType": "surplusWithoutPendingClaim",
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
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
        "isPublic": "1",
        import requests
import time
import os
import csv
import re

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DETAIL_URL = f"{BASE}/public/cases/getCaseDetail"
DOC_URL = f"{BASE}/public/cases/getCaseDocuments"

OUTPUT_DIR = "output_lee"
os.makedirs(OUTPUT_DIR, exist_ok=True)

session = requests.Session()

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Not(A:Brand";v="24", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000

OUTPUT_DIR = "cases_clean"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CSV_PATH = os.path.join(OUTPUT_DIR, "results.csv")


def clean_filename(name):
    name = re.sub(r'[^\w\s-]', '', name)
    name = name.replace(" ", "_")
    return name[:120]


def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def is_real_person(name):
    name = name.lower()
    bad_words = [
        "llc", "l.l.c", "inc", "corp", "corporation",
        "company", "co.", "trust", "estate",
        "bank", "association", "holdings"
    ]
    return not any(word in name for word in bad_words)


def has_surplus_letter(docs):
    for d in docs:
        if "surplus letter" in d["name"].lower():
            return True
    return False


# -----------------------
# SESSION
# -----------------------

def warmup():
    print("🔄 Warming session...")
    
    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)
    
    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # ✅ REQUIRED (fix crash, no logic change)
    page = 1

    # 🔥 ONLY CHANGE: payload expanded
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",

        # added params
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterMinimumBidAmount": "",

        "filterParties": "",
        "filterAddress": "",
        "filterState": "",
        "filterZipCode": "",
        "filterOpeningBid": ""
    }

    session.post(LIST_URL, headers=HEADERS, data=payload)

    print("✅ Cookies:", session.cookies.get_dict())


def get_cases(page):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",

        # added params
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterMinimumBidAmount": "",

        "filterParties": "",
        "filterAddress": "",
        "filterState": "",
        "filterZipCode": "",
        "filterOpeningBid": ""
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    print("STATUS:", res.status_code)

    if res.status_code != 200:
        print("❌ Failed page", page)
        return []

    return res.json().get("data", [])


def get_documents(case_id):
    payload = {"caseId": case_id}
    res = session.post(DOC_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return []

    return res.json().get("data", [])


def run():
    print("🚀 STARTING CLEAN PIPELINE")

    warmup()

    results = []
    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        cases = get_cases(page)
        if not cases:
            break

        for c in cases:
            case_number = c["caseNumber"]
            case_id = c["caseId"]
            amount = parse_money(c.get("surplusAmount", "0"))

            if amount < 25000:
                continue

            print(f"🔎 {case_number} | ${amount}")

            docs = get_documents(case_id)

            if not has_surplus_letter(docs):
                continue

            results.append({
                "caseNumber": case_number,
                "caseId": case_id,
                "amount": amount
            })

            print(f"✅ SAVED CLEAN CASE: {case_number}")

        page += 1

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "caseNumber", "caseId", "amount"
        ])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ DONE — {len(results)} clean cases saved")
    print(f"📄 CSV: {CSV_PATH}")


if __name__ == "__main__":
    run()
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

def run():
    print("🚀 STARTING PIPELINE")

    warmup()

    page = 1
    results = []

    while True:
        print(f"\n--- Page {page} ---")
        rows = get_cases(page)

        if not rows:
            print("✅ Done paging")
            break

        for r in rows:
            cells = r.find_all("td")

            if len(cells) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cells[2].get_text(strip=True)
            surplus = parse_money(cells[7].get_text(strip=True))

            print(f"DEBUG → {case_number} | ID: {case_id} | ${surplus}")

            if not case_id or not case_number:
                continue

            if surplus < MIN_SURPLUS:
                continue

            docs = get_documents(case_id)

            if not has_surplus_letter(docs):
                continue

            parties = get_parties(case_id)
            owners = [p for p in parties if is_real_person(p)]

            if not owners:
                continue

            # ✅ ADD TO CSV
            for owner in owners:
                results.append({
                    "case_number": case_number,
                    "case_id": case_id,
                    "owner": owner,
                    "surplus": surplus
                })

            # SAVE JSON
            case_dir = os.path.join(OUTPUT_DIR, case_number)
            os.makedirs(case_dir, exist_ok=True)

            with open(os.path.join(case_dir, "info.json"), "w") as f:
                json.dump({
                    "case_number": case_number,
                    "case_id": case_id,
                    "surplus": surplus,
                    "owners": owners
                }, f, indent=2)

            print(f"✅ Saved case: {case_number}")

            # DOWNLOAD PDFs
            for doc in docs:
                name = doc["name"].lower()
                if "surplus" in name:
                    download_pdf(case_number, doc, case_dir)

            time.sleep(0.5)

        page += 1
        time.sleep(1)

    # ---------------- CSV WRITE ---------------- #
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "case_number", "case_id", "owner", "surplus"
        ])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ DONE → {len(results)} rows saved to {CSV_PATH}")


if __name__ == "__main__":
    run()