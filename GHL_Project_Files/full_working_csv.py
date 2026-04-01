# file: lee_cases_to_csv_403fix.py

import requests
from bs4 import BeautifulSoup
import time
import csv
import os


BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"

MIN_SURPLUS = 25000
OUTPUT_FILE = "output_lee/cases.csv"

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
    "Origin": BASE,
    "Referer": LIST_URL,
    "Connection": "keep-alive"
}

# 🔴 OPTIONAL: paste cookies from browser here if 403 persists
# HEADERS["Cookie"] = "PASTE_COOKIE_HERE"


def clean_money(val):
    try:
        return float(val.replace("$", "").replace(",", "").strip())
    except:
        return 0.0


def warmup():
    print("🔄 Warming up session...")

    session.get(BASE)
    time.sleep(1)

    session.get(LIST_URL)
    time.sleep(1)

    session.get(f"{BASE}/public/cases")
    time.sleep(1)

    print("[COOKIES]", session.cookies.get_dict())


def get_rows(page):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterSaleDateStart": "01/01/2026",
        "filterSaleDateStop": "03/31/2026",
        "filterBalanceType": "surplusWithoutPendingClaim"
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    # 🔥 retry if blocked
    if res.status_code == 403:
        print("⚠️ 403 detected → retrying after warmup...")
        warmup()
        res = session.post(LIST_URL, headers=HEADERS, data=payload)

    print(f"\n[PAGE {page}] STATUS:", res.status_code)
    print("[RESPONSE PREVIEW]\n", res.text[:1000])

    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select("table tbody tr")

    print(f"[PAGE {page}] ROWS FOUND:", len(rows))

    return rows


def extract_case(row):
    cols = row.find_all("td")

    if len(cols) < 6:
        return None

    case_number = cols[0].get_text(strip=True)
    defendant = cols[1].get_text(strip=True)
    sale_date = cols[2].get_text(strip=True)
    status = cols[3].get_text(strip=True)
    surplus_text = cols[5].get_text(strip=True)

    surplus = clean_money(surplus_text)

    return {
        "case_number": case_number,
        "defendant": defendant,
        "sale_date": sale_date,
        "status": status,
        "surplus": surplus
    }


def run():
    print("🔌 Starting pipeline...")
    warmup()

    os.makedirs("output_lee", exist_ok=True)

    all_cases = []
    page = 1
    max_pages = 10  # debug limit

    while page <= max_pages:
        print(f"\n--- Page {page} ---")

        rows = get_rows(page)

        if not rows:
            print("⚠️ No rows returned → payload or auth issue")
            break

        for row in rows:
            case = extract_case(row)

            if not case:
                continue

            print(f"[ROW] {case['case_number']} | ${case['surplus']:,.2f}")

            if case["surplus"] >= MIN_SURPLUS:
                print(f"💰 MATCH: {case['case_number']}")
                all_cases.append(case)

        page += 1
        time.sleep(1)

    if all_cases:
        keys = all_cases[0].keys()

        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(all_cases)

        print(f"\n✅ CSV saved: {OUTPUT_FILE}")
    else:
        print("\n❌ No matching cases found")


if __name__ == "__main__":
    run()