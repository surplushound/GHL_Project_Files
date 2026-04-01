# file: lee_full_pipeline.py

import requests
from bs4 import BeautifulSoup
import time
import os
import json
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed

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
        "filterCasesPerPage": "20",
        "filterFiltered": "1",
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
    rows = soup.select("table tr")
    parties_list = []

    for r in rows:
        text = r.get_text(strip=True)
        if text:
            # attempt to split "Role: Name" if exists
            if ":" in text:
                role, name = text.split(":", 1)
                parties_list.append({"role": role.strip(), "name": name.strip()})
            else:
                parties_list.append({"role": "", "name": text.strip()})

    return parties_list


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
            print([c.get_text(strip=True) for c in cells])
            if len(cells) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cells[2].get_text(strip=True)
            parcel_number = cells[3].get_text(strip=True)
            property_address = cells[4].get_text(strip=True)
            sale_date = cells[5].get_text(strip=True)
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

            # EXTRACT OWNERS
            owners = []
            for p in parties:
                if p.get("role", "").lower() in ["defendant", "owner"]:
                    name = p.get("name")
                    if name:
                        owners.append(name)

            # CREATE CASE DIRECTORY
            case_dir = os.path.join(OUTPUT_DIR, case_number)
            os.makedirs(case_dir, exist_ok=True)

            print(f"✅ Processing case: {case_number}")

            # FILTER SURPLUS DOCS
            surplus_docs = [doc for doc in docs if "surplus" in doc.get("name", "").lower()]

            # PARALLEL PDF DOWNLOADS
            def safe_download(doc):
                try:
                    download_pdf(case_number, doc, case_dir)
                except Exception as e:
                    print(f"❌ PDF download failed for {case_number}: {e}")

            with ThreadPoolExecutor(max_workers=5) as executor:
                futures = [executor.submit(safe_download, doc) for doc in surplus_docs]
                for _ in as_completed(futures):
                    pass  # waits until all PDFs are done

            # BUILD FINAL CASE RECORD
            case_data = {
                "case_number": case_number,
                "parcel_number": parcel_number,
                "property_address": property_address,
                "sale_date": sale_date,
                "surplus": surplus,
                "owners": owners
            }

            # APPEND TO MASTER LIST
            results.append(case_data)

    # WRITE CSV
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["case_number", "parcel_number", "property_address", "sale_date", "surplus", "owners"])
        writer.writeheader()
        for row in results:
            writer.writerow(row)

    print(f"\n✅ Pipeline complete! Saved {len(results)} cases to {CSV_PATH}")


if __name__ == "__main__":
    run()