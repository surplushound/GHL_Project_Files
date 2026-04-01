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

TARGET_START_DATE = "01/01/2026"
TARGET_END_DATE = "03/27/2026"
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


# ✅ NEW PARSER (AFTER PAYLOAD — SAFE)
import re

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
        c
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

            parsed_owners = []

            for p in parties:
                name, street, city, state, zip_code = split_name_address(p)

                if not is_real_person(name):
                    continue

                parsed_owners.append({
                    "name": name,
                    "street": street,
                    "city": city,
                    "state": state,
                    "zip": zip_code
                })

            if not parsed_owners:
                continue

            case_dir = os.path.join(OUTPUT_DIR, case_number)
            os.makedirs(case_dir, exist_ok=True)

            for owner in parsed_owners:
                results.append({
                "case_number": case_number,
                "case_id": case_id,
                "owner": owner["name"],
                "street": owner["street"],
                "city": owner["city"],
                "state": owner["state"],
                "zip": owner["zip"],
                "parcel": parcel,
                "sale_date": sale_date,
                "status": status,
                "surplus": surplus,
                "MinimumBidAmount": minimum_bid
    })

            with open(os.path.join(case_dir, "info.json"), "w") as f:
                json.dump({
                    "case_number": case_number,
                    "case_id": case_id,
                    "surplus": surplus,
                    "owners": parsed_owners
                }, f, indent=2)

            print(f"✅ Saved case: {case_number}")

            for doc in docs:
                if "surplus" in doc["name"].lower():
                    download_pdf(case_number, doc, case_dir)

            time.sleep(0.5)

        page += 1
        time.sleep(1)

    # CSV
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "case_number"
            "owner"
            "street"
            "city"
            "state"
            "zip"
            "parcel"
            "sale_date"
            "status"
            "surplus"
            "MinimumBidAmount"
        ])

        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ DONE → {len(results)} rows saved to {CSV_PATH}")


if __name__ == "__main__":
    run()