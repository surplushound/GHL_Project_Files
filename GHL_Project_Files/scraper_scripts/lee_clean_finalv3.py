import requests
from bs4 import BeautifulSoup
import csv
import time
import re

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/details"

TARGET_DATE = "03/24/2026"
MIN_SURPLUS = 10000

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


def extract_money(text):
    match = re.search(r"\$[\d,]+(?:\.\d{2})?", text)
    if match:
        return float(match.group().replace("$", "").replace(",", ""))
    return 0


def extract_date(text):
    match = re.search(r"\d{2}/\d{2}/\d{4}", text)
    if match:
        return match.group()
    return ""


def get_cases():
    print("🔌 Starting session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # warm-up (required)
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    time.sleep(1)

    cases = []
    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "0",   # 🔥 CRITICAL FIX
            "isPublic": "1",

            # keep status filter only
            "filterCaseStatus": "144",

            # full payload (prevents server weirdness)
            "filterDateType": "",
            "filterDateFrom": "",
            "filterDateTo": "",
            "filterAttorney": "",
            "filterPlaintiff": "",
            "filterDefendant": "",
            "filterCaseNumber": "",
            "filterParcelNumber": "",
            "filterPropertyAddress": "",
            "filterSaleNumber": "",
            "filterClaimStatus": "",
            "filterBalanceType": "",
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print(f"Status: {res.status_code}")

        if res.status_code != 200:
            print("❌ Request failed")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            print("✅ No more rows")
            break

        for r in rows:
            case_id = r.get("data-caseid")

            cols = r.find_all("td")
            if len(cols) < 3:
                continue

            case_number = cols[2].text.strip()

            cases.append({
                "caseID": case_id,
                "caseNumber": case_number
            })

        print(f"📦 Collected: {len(rows)} cases")
        page += 1
        time.sleep(1)

    return cases


def get_details(case):
    res = session.post(DETAILS_URL, headers=HEADERS, data={
        "caseID": case["caseID"],
        "isPublic": "1"
    })

    if res.status_code != 200:
        return None

    soup = BeautifulSoup(res.text, "html.parser")
    full_text = soup.get_text(" ", strip=True)

    # 🔥 REAL extraction
    sale_date = extract_date(full_text)

    # get largest $ value (best available proxy for surplus)
    money_values = re.findall(r"\$[\d,]+(?:\.\d{2})?", full_text)
    surplus = 0
    for m in money_values:
        val = float(m.replace("$", "").replace(",", ""))
        if val > surplus:
            surplus = val

    # owners
    owners = []
    for row in soup.select("tr"):
        txt = row.get_text(" ", strip=True)

        if "DEFENDANT" in txt.upper():
            if not any(x in txt.upper() for x in ["LLC", "INC", "BANK", "TRUST"]):
                owners.append(txt)

    # address
    address = ""
    for td in soup.select("td"):
        t = td.get_text(" ", strip=True)
        if any(s in t.upper() for s in [" ST", " RD", " AVE", " DR", " LN", " BLVD", " CT"]):
            address = t
            break

    return {
        "caseNumber": case["caseNumber"],
        "saleDate": sale_date,
        "surplus": surplus,
        "address": address,
        "owners": ", ".join(owners)
    }


def run():
    cases = get_cases()
    print(f"\n📊 Total pulled: {len(cases)}")

    final = []

    for c in cases:
        print(f"🔍 Checking: {c['caseNumber']}")

        details = get_details(c)
        if not details:
            continue

        # 🔥 REAL FILTERS HERE
        if details["saleDate"] != TARGET_DATE:
            continue

        if details["surplus"] < MIN_SURPLUS:
            continue

        print(f"💰 MATCH: {details['caseNumber']} | ${details['surplus']}")

        final.append(details)
        time.sleep(0.5)

    with open("lee_final.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["caseNumber", "saleDate", "surplus", "address", "owners"]
        )
        writer.writeheader()
        writer.writerows(final)

    print(f"\n✅ DONE — {len(final)} matches")


if __name__ == "__main__":
    run()