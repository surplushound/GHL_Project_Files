# file: lee_full_pipeline_fixed.py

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
    "X-Requested-With": "XMLHttpRequest",
}

MIN_SURPLUS = 25000


def parse_money(val: str) -> float:
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0.0


def has_surplus_letter(docs):
    return any("surplus letter" in d["name"].lower() for d in docs)


def warmup():
    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)
    session.get(LIST_URL, headers=HEADERS)
    time.sleep(0.5)


def get_cases(page: int):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "20",
        "filterFiltered": "1",
        "isPublic": "1",
        "filterBalanceType": "surplusWithoutPendingClaim",
        "filterSaleDateStart": "02/01/2026",
        "filterSaleDateStop": "03/27/2026",
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return soup.select("tr.load-case")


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
    parties = []

    for r in soup.select("table tr"):
        text = r.get_text(strip=True)
        if not text:
            continue

        if ":" in text:
            role, name = text.split(":", 1)
            parties.append({"role": role.strip(), "name": name.strip()})
        else:
            parties.append({"role": "", "name": text.strip()})

    return parties


def download_pdf(doc, case_dir):
    res = session.post(DOC_LINK_URL, headers=HEADERS, data={
        "documentID": doc["id"],
        "caseLogID": doc["id"],
        "type": "CASE_LOG",
        "isPublic": "1"
    })

    if res.status_code != 200:
        return

    try:
        link = res.json().get("DATA", {}).get("DOCUMENTLINK")
        if not link:
            return

        filename = doc["name"].replace(" ", "_").replace("/", "_") + ".pdf"
        path = os.path.join(case_dir, filename)

        if os.path.exists(path):
            return  # avoid duplicate download

        pdf = session.get(link)
        with open(path, "wb") as f:
            f.write(pdf.content)

        print(f"📄 Saved: {filename}")

    except:
        pass


def run():
    print("🚀 STARTING")

    warmup()

    page = 1
    results = []
    seen_cases = set()  # 🔑 prevent duplicates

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

            if not case_id or not case_number:
                continue

            if case_number in seen_cases:
                continue  # 🔑 skip duplicates

            if surplus < MIN_SURPLUS:
                continue

            docs = get_documents(case_id)

            if not has_surplus_letter(docs):
                continue

            seen_cases.add(case_number)

            case_dir = os.path.join(OUTPUT_DIR, case_number)
            os.makedirs(case_dir, exist_ok=True)

            print(f"✅ Processing case: {case_number}")

            surplus_docs = [d for d in docs if "surplus" in d["name"].lower()]

            with ThreadPoolExecutor(max_workers=5) as ex:
                futures = [ex.submit(download_pdf, d, case_dir) for d in surplus_docs]
                for _ in as_completed(futures):
                    pass

            results.append({
                "case_number": case_number,
                "surplus": surplus,
            })

        page += 1  # 🔥 CRITICAL FIX

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["case_number", "surplus"])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ Done: {len(results)} cases")


if __name__ == "__main__":
    run()