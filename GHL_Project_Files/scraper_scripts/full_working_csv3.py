# file: lee_final_pipeline.py

import requests
from bs4 import BeautifulSoup
import time
import os
import json

BASE = "https://lee.realtdm.com"

LIST_URL = f"{BASE}/public/cases/list"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"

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

    # 🔥 THESE ARE CRITICAL
    "sec-ch-ua": '"Chromium";v="122", "Not(A:Brand";v="24", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000


# -----------------------
# HELPERS
# -----------------------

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


def has_valid_surplus(documents):
    for doc in documents:
        name = doc["name"].lower()
        if "surplus letter" in name:
            return True
    return False


def has_surplus_claim(documents):
    for doc in documents:
        name = doc["name"].lower()
        if "surplus claim" in name:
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
    time.sleep(0.5)

    # 🔥 CRITICAL: prime with initial POST
    payload = {
        "filterPageNumber": "1",
        "filterCasesPerPage": "1",
        "filterFiltered": "1",
        "isPublic": "1"
    }

    session.post(LIST_URL, headers=HEADERS, data=payload)

    print("✅ Cookies:", session.cookies.get_dict())


# -----------------------
# CORE FETCHERS
# -----------------------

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
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    print("STATUS:", res.status_code)

    if res.status_code != 200:
        print("❌ Failed page", page)
        print(res.text[:300])
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select("tr.load-case")

    print("ROWS FOUND:", len(rows))

    return rows

    if res.status_code != 200:
        print(f"❌ Failed page {page}")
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


def get_parties(case_id):
    res = session.post(PARTIES_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1"
    })

    parties = []

    if res.status_code == 200:
        soup = BeautifulSoup(res.text, "html.parser")

        for row in soup.select("table tr"):
            text = row.get_text(strip=True)
            if text:
                parties.append(text)

    return parties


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
        data = res.json()
        link = data.get("DATA", {}).get("DOCUMENTLINK")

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


# -----------------------
# MAIN PIPELINE
# -----------------------

def run():
    print("🚀 STARTING PIPELINE")
    warmup()

    page = 1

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

            # -----------------------
            # DOCUMENT FILTERING
            # -----------------------
            docs = get_documents(case_id)

            if not has_valid_surplus(docs):
                continue

            if has_surplus_claim(docs):
                print("❌ Claim found — skipping")
                continue

            # -----------------------
            # PARTY FILTERING
            # -----------------------
            parties = get_parties(case_id)

            real_owners = [p for p in parties if is_real_person(p)]

            if not real_owners:
                print("❌ No valid human owners")
                continue

            # -----------------------
            # CREATE CASE FOLDER
            # -----------------------
            case_dir = os.path.join(OUTPUT_DIR, case_number)
            os.makedirs(case_dir, exist_ok=True)

            # -----------------------
            # SAVE JSON
            # -----------------------
            data = {
                "case_number": case_number,
                "case_id": case_id,
                "surplus": surplus,
                "owners": real_owners
            }

            with open(os.path.join(case_dir, "info.json"), "w") as f:
                json.dump(data, f, indent=2)

            print(f"✅ Saved case: {case_number}")

            # -----------------------
            # DOWNLOAD PDFs
            # -----------------------
            for doc in docs:
                name = doc["name"].lower()

                if "surplus" in name or "final judgment" in name:
                    download_pdf(case_number, doc, case_dir)

            time.sleep(0.5)

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()