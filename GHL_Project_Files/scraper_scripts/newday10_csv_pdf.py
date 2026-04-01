import requests
from bs4 import BeautifulSoup
import time
import os
import json
import csv

# ---------------- CONFIG ----------------

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"

OUTPUT_DIR = "lee_county"
RAW_DIR = os.path.join(OUTPUT_DIR, "cases")
CSV_DIR = os.path.join(OUTPUT_DIR, "csv")

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(CSV_DIR, exist_ok=True)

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

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000


# ---------------- HELPERS ----------------

def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def is_real_person(name):
    bad = ["LLC","INC","CORP","COMPANY","CO.","BANK","TRUST","FBO","ESTATE","HOLDINGS","GROUP"]
    return not any(x in name.upper() for x in bad)


# ---------------- SCRAPER ----------------

def run():
    print("🔌 Starting session...")

    # Warm-up (CRITICAL)
    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
        "filterBalanceType": "surplus_without_pending_claim"
    })

    time.sleep(1)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "20",
            "filterFiltered": "1",
            "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterSaleDateStart": TARGET_DATE,
            "filterSaleDateStop": TARGET_DATE,
            "filterBalanceType": "surplus_without_pending_claim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print("Status:", res.status_code)

        if res.status_code != 200:
            print("❌ Failed request")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            print("✅ Done")
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]
            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]
            parcel = cols[5]
            sale_date = cols[6]
            surplus_str = cols[7]
            surplus_val = parse_money(surplus_str)

            print(f"→ {case_number} | ${surplus_val}")

            # ---------------- DOCUMENTS ----------------

            d_res = session.post(
                DOCS_URL,
                headers=HEADERS,
                data={
                    "caseId": case_id,
                    "isPublic": "1",
                    "pageSize": "100"
                }
            )

            documents = []

            if d_res.status_code == 200:
                d_soup = BeautifulSoup(d_res.text, "html.parser")

                for row in d_soup.select("table tr"):
                    tds = row.find_all("td")
                    if len(tds) < 2:
                        continue

                    name = tds[0].get_text(strip=True)

                    btn = row.find("button")
                    if not btn:
                        continue

                    doc_id = btn.get("data-documentid")

                    if doc_id:
                        documents.append({
                            "id": doc_id,
                            "name": name
                        })

            # ---------------- CLAIM FILTER ----------------

            has_claim = False
            for doc in documents:
                name = doc["name"].lower()

                if "surplus claim" in name:
                    print(f"❌ CLAIM FOUND: {doc['name']}")
                    has_claim = True
                    break

            # ---------------- PARTIES ----------------

            p_res = session.post(
                PARTIES_URL,
                headers=HEADERS,
                data={
                    "caseId": case_id,
                    "isPublic": "1",
                    "pageSize": "100"
                }
            )

            parties = []

            if p_res.status_code == 200:
                p_soup = BeautifulSoup(p_res.text, "html.parser")

                for row in p_soup.select("table tr"):
                    tds = row.find_all("td")
                    if len(tds) < 7:
                        continue

                    parties.append({
                        "name": tds[0].get_text(strip=True),
                        "role": tds[1].get_text(strip=True),
                        "street": tds[2].get_text(strip=True),
                        "city": tds[3].get_text(strip=True),
                        "state": tds[4].get_text(strip=True),
                        "zip": tds[5].get_text(strip=True)
                    })

            # ---------------- SAVE JSON ----------------

            case_data = {
                "case_number": case_number,
                "parcel": parcel,
                "sale_date": sale_date,
                "surplus": surplus_str,
                "documents": documents,
                "parties": parties,
                "has_claim": has_claim
            }

            with open(os.path.join(RAW_DIR, f"{case_number}.json"), "w") as f:
                json.dump(case_data, f, indent=2)

        page += 1
        time.sleep(1)


    # ---------------- EXPORT CSV ----------------

    print("\n📄 Building CSV...")

    output_file = os.path.join(CSV_DIR, "final_filtered.csv")

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Case Number",
            "Owner Name",
            "Street",
            "City",
            "State",
            "Zip",
            "Surplus",
            "Sale Date"
        ])

        for file in os.listdir(RAW_DIR):
            if not file.endswith(".json"):
                continue

            data = json.load(open(os.path.join(RAW_DIR, file)))

            if parse_money(data["surplus"]) < MIN_SURPLUS:
                continue

            if data.get("has_claim"):
                continue

            for p in data["parties"]:
                if p["role"] != "OWNER":
                    continue

                if not is_real_person(p["name"]):
                    continue

                writer.writerow([
                    data["case_number"],
                    p["name"],
                    p["street"],
                    p["city"],
                    p["state"],
                    p["zip"],
                    data["surplus"],
                    data["sale_date"]
                ])

    print("✅ DONE — CSV READY")


# ---------------- RUN ----------------

if __name__ == "__main__":
    run()