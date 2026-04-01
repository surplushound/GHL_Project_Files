# file: lee_FINAL_date_fixed.py

import requests
from bs4 import BeautifulSoup
import time
import os
import csv
import re

BASE = "https://lee.realtdm.com"

LIST_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"
DETAIL_URL = f"{BASE}/public/cases/dspCaseDetail"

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

MIN_SURPLUS = 25000


# ---------------- DATE WINDOWS (ONLY ADDITION) ---------------- #

DATE_RANGES = [
    ("01/01/2026", "01/31/2026"),
    ("02/01/2026", "02/28/2026"),
    ("03/01/2026", "03/27/2026"),
]


# ---------------- HELPERS ---------------- #

def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def normalize_street(street):
    replacements = {
        " STREET": " ST",
        " ROAD": " RD",
        " DRIVE": " DR",
        " AVENUE": " AVE",
        " BOULEVARD": " BLVD",
        " LANE": " LN",
        " COURT": " CT"
    }

    s = street.upper()
    for k, v in replacements.items():
        if s.endswith(k):
            s = s.replace(k, v)
    return s


def is_real_person(name):
    bad = ["llc", "inc", "corp", "bank", "trust", "company"]
    return not any(b in name.lower() for b in bad)


def split_name_address(text):
    text = text.replace("DEFENDANT:", "").strip()

    match = re.search(
        r"(.+?)\s+(\d+\s.+?)\s+([A-Z\s]+)\s+([A-Z]{2})\s+(\d{5})$",
        text
    )

    if not match:
        return text, "", "", "", ""

    return (
        match.group(1).strip(),
        normalize_street(match.group(2)),
        match.group(3).strip(),
        match.group(4),
        match.group(5)
    )


def split_property_address(addr):
    match = re.search(
        r"(.+?),\s*([A-Za-z\s]+),\s*([A-Z]{2})\s*(\d{5})",
        addr
    )

    if not match:
        return addr, "", "", ""

    return (
        normalize_street(match.group(1)),
        match.group(2).upper(),
        match.group(3),
        match.group(4)
    )


def has_surplus_letter(docs):
    return any("surplus" in d["name"].lower() for d in docs)


# ---------------- WARMUP ---------------- #

def warmup():
    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)
    session.get(LIST_URL, headers=HEADERS)
    time.sleep(0.5)


# ---------------- FETCH ---------------- #

def get_cases(page, start_date, end_date):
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
        "filterSaleDateStart": start_date,
        "filterSaleDateStop": end_date,
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)
    soup = BeautifulSoup(res.text, "html.parser")
    return soup.select("tr.load-case")


def get_case_details(case_id):
    res = session.post(DETAIL_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1"
    })

    if res.status_code != 200:
        return "", 0

    soup = BeautifulSoup(res.text, "html.parser")
    tds = soup.find_all("td")

    property_address = ""
    minimum_bid = 0

    for i in range(len(tds)):
        label = tds[i].get_text(strip=True).lower()

        if "property address" in label:
            if i + 1 < len(tds):
                property_address = tds[i+1].get_text(strip=True)

        if "opening bid" in label:
            if i + 1 < len(tds):
                minimum_bid = parse_money(tds[i+1].get_text(strip=True))

    return property_address, minimum_bid


def get_documents(case_id):
    res = session.post(DOCS_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1"
    })

    soup = BeautifulSoup(res.text, "html.parser")
    docs = []

    for row in soup.select("table tr"):
        btn = row.find("button")
        if not btn:
            continue

        doc_id = btn.get("data-documentid")
        name = row.get_text(strip=True)

        if doc_id:
            docs.append({"id": doc_id, "name": name})

    return docs


def get_parties(case_id):
    res = session.post(PARTIES_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1"
    })

    soup = BeautifulSoup(res.text, "html.parser")
    return [r.get_text(strip=True) for r in soup.select("table tr")]


def download_pdf(case_number, doc, case_dir):
    res = session.post(DOC_LINK_URL, headers=HEADERS, data={
        "documentID": doc["id"],
        "caseLogID": doc["id"],
        "type": "CASE_LOG",
        "isPublic": "1"
    })

    try:
        link = res.json()["DATA"]["DOCUMENTLINK"]
        pdf = session.get(link)

        filename = doc["name"].replace(" ", "_") + ".pdf"

        with open(os.path.join(case_dir, filename), "wb") as f:
            f.write(pdf.content)
    except:
        pass


# ---------------- MAIN ---------------- #

def run():
    warmup()

    results = []
    seen = set()

    for start_date, end_date in DATE_RANGES:
        print(f"\n### RANGE: {start_date} → {end_date} ###")

        page = 1

        while True:
            print(f"--- Page {page} ---")
            rows = get_cases(page, start_date, end_date)

            if not rows:
                print("No rows found — moving to next range")
                break

            for r in rows:
                cells = r.find_all("td")
                if len(cells) < 8:
                    continue

                case_number = cells[2].get_text(strip=True)
                parcel = cells[5].get_text(strip=True)
                sale_date = cells[6].get_text(strip=True)
                surplus = parse_money(cells[7].get_text(strip=True))
                case_id = r.get("data-caseid")

                if surplus < MIN_SURPLUS:
                    continue

                property_address, minimum_bid = get_case_details(case_id)
                prop_street, prop_city, prop_state, prop_zip = split_property_address(property_address)

                docs = get_documents(case_id)
                if not has_surplus_letter(docs):
                    continue

                parties = get_parties(case_id)

                case_dir = os.path.join(OUTPUT_DIR, case_number)
                os.makedirs(case_dir, exist_ok=True)

                for p in parties:
                    name, street, city, state, zip_code = split_name_address(p)

                    if not is_real_person(name):
                        continue

                    key = (case_number, name)
                    if key in seen:
                        continue
                    seen.add(key)

                    parts = name.split()
                    first = parts[0] if parts else ""
                    last = parts[-1] if len(parts) > 1 else ""

                    results.append({
                        "case_number": case_number,
                        "first_name": first,
                        "last_name": last,
                        "owner_street": street,
                        "owner_city": city,
                        "owner_state": state,
                        "owner_zip": zip_code,
                        "property_street": prop_street,
                        "property_city": prop_city,
                        "property_state": prop_state,
                        "property_zip": prop_zip,
                        "parcel": parcel,
                        "sale_date": sale_date,
                        "minimum_bid": minimum_bid,
                        "surplus": surplus
                    })

                for d in docs:
                    if "surplus" in d["name"].lower():
                        download_pdf(case_number, d, case_dir)

            page += 1
            time.sleep(1)

    if not results:
        print("⚠️ No results collected — check filters")
        return

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ DONE: {len(results)} cases saved")


if __name__ == "__main__":
    run()