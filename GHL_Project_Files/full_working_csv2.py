# file: lee_full_scaled_pipeline.py

import requests
from bs4 import BeautifulSoup
import time
import os
import json
import csv

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"

OUTPUT_DIR = "output_lee"
RAW_DIR = os.path.join(OUTPUT_DIR, "cases")
PDF_DIR = os.path.join(OUTPUT_DIR, "pdfs")
CSV_FILE = os.path.join(OUTPUT_DIR, "final.csv")

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(PDF_DIR, exist_ok=True)

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000


def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def warmup():
    print("🔄 Warming up session...")

    res1 = session.get(BASE)
    res2 = session.get(LIST_URL)

    print("[COOKIES AFTER WARMUP]", session.cookies.get_dict())


def get_cases(page):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",
        "filterFiltered": "1",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
        "filterBalanceType": "surplus_without_pending_claim"
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        print("❌ Failed page", page)
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return soup.select("tr.load-case")


def get_documents(case_id):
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


def download_pdf(case_number, doc):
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
        data = res.json()
        link = data.get("DATA", {}).get("DOCUMENTLINK")

        if not link:
            return

        case_folder = os.path.join(PDF_DIR, case_number)
        os.makedirs(case_folder, exist_ok=True)

        filename = f"{doc['name'].replace(' ', '_')}.pdf"
        path = os.path.join(case_folder, filename)

        pdf = session.get(link)

        with open(path, "wb") as f:
            f.write(pdf.content)

        print(f"📄 {case_number} → {filename}")

    except:
        pass


def run():
    print("🚀 FULL SCALE RUN")
    warmup()

    page = 1
    all_rows = []

    while True:
        print(f"\n--- Page {page} ---")
        rows = get_cases(page)

        if not rows:
            print("✅ Done paging")
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]
            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]
            surplus = parse_money(cols[7])

            if surplus < MIN_SURPLUS:
                continue

            print(f"💰 {case_number} | ${surplus}")

            docs = get_documents(case_id)

            has_claim = any("claim" in d["name"].lower() for d in docs)
            if has_claim:
                print("❌ claim found, skipping PDFs")
                continue

            for doc in docs:
                if "surplus" not in doc["name"].lower():
                    continue

                download_pdf(case_number, doc)

            all_rows.append({
                "case_number": case_number,
                "surplus": surplus
            })

        page += 1
        time.sleep(1)

    # CSV OUTPUT
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["case_number", "surplus"])
        writer.writeheader()
        writer.writerows(all_rows)

    print("✅ DONE")


if __name__ == "__main__":
    run()