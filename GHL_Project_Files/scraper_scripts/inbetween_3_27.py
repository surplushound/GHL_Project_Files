# file: lee_full_pipeline_session_based.py

import requests
from bs4 import BeautifulSoup
import time
import os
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
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0",
    "X-Requested-With": "XMLHttpRequest"
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000


# ---------------- HELPERS ---------------- #

def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def has_surplus_letter(docs):
    return any("surplus" in d["name"].lower() for d in docs)


# ---------------- SESSION ---------------- #

def warmup():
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


# ---------------- FETCH ---------------- #

def get_cases():
    payload = {
        "filterPageNumber": "1",   # must stay constant
        "filterCasesPerPage": "20",
        "filterFiltered": "1",
        "isPublic": "1",
        "filterBalanceType": "surplusWithoutPendingClaim",
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return soup.select("tr.load-case")


# ---------------- MAIN ---------------- #

def run():
    print("🚀 STARTING SESSION-BASED PIPELINE")

    warmup()

    seen_cases = set()
    results = []

    while True:
        rows = get_cases()

        if not rows:
            print("✅ No more rows")
            break

        new_data_found = False

        for r in rows:
            cells = r.find_all("td")
            if len(cells) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cells[2].get_text(strip=True)

            if case_number in seen_cases:
                continue

            seen_cases.add(case_number)
            new_data_found = True

            parcel = cells[3].get_text(strip=True)
            address = cells[4].get_text(strip=True)
            sale_date = cells[5].get_text(strip=True)
            surplus = parse_money(cells[7].get_text(strip=True))

            if surplus < MIN_SURPLUS:
                continue

            docs = session.post(DOCS_URL, headers=HEADERS, data={
                "caseId": case_id,
                "isPublic": "1"
            })

            # minimal doc check
            if "surplus" not in docs.text.lower():
                continue

            parties = session.post(PARTIES_URL, headers=HEADERS, data={
                "caseId": case_id,
                "isPublic": "1"
            })

            owners = []
            soup = BeautifulSoup(parties.text, "html.parser")
            for row in soup.select("tr"):
                text = row.get_text(strip=True)
                if "defendant" in text.lower() or "owner" in text.lower():
                    owners.append(text)

            results.append({
                "case_number": case_number,
                "parcel": parcel,
                "address": address,
                "sale_date": sale_date,
                "surplus": surplus,
                "owners": owners
            })

            print(f"✅ {case_number} | ${surplus}")

        if not new_data_found:
            print("🛑 Session exhausted (no new cases)")
            break

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"🎯 DONE — {len(results)} cases saved")


if __name__ == "__main__":
    run()