import requests
from bs4 import BeautifulSoup
import csv
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/details"

TARGET_SALE_DATE = "02/10/2026"   # 🔥 CHANGE THIS AS NEEDED

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest",
    "Connection": "keep-alive"
}


def establish_session():
    print("🔌 Establishing session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(2)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(2)

    # 🔥 warm-up (critical)
    res = session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    print(f"Warm-up status: {res.status_code}")
    time.sleep(2)


def get_cases():
    cases = []
    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "isPublic": "1",
            "filterCaseStatus": "144"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print(f"Status: {res.status_code}")

        if res.status_code != 200:
            print("❌ Failed")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            print("✅ No more rows")
            break

        for r in rows:
            cols = r.find_all("td")

            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2].text.strip()
            filed_date = cols[3].text.strip()
            sale_date = cols[6].text.strip()

            # 🔥 FILTER BY SALE DATE ONLY
            if TARGET_SALE_DATE not in sale_date:
                continue
                
            print(f"✅ MATCH: {case_number} | sale: {sale_date}")

            cases.append({
                "caseID": case_id,
                "caseNumber": case_number,
                "saleDate": sale_date,
                "filedDate": filed_date
            })

        page += 1
        time.sleep(1)

    return cases


def get_details(case_id):
    res = session.post(DETAILS_URL, headers=HEADERS, data={
        "caseID": case_id,
        "isPublic": "1"
    })

    if res.status_code != 200:
        return [], "", ""

    soup = BeautifulSoup(res.text, "html.parser")

    owners = []
    address = ""
    raw_text = soup.get_text(" ", strip=True)

    # 🔍 OWNER extraction
    for row in soup.select("tr"):
        txt = row.get_text(" ", strip=True)

        if "DEFENDANT" in txt.upper():
            if any(x in txt.upper() for x in ["LLC", "INC", "BANK", "TRUST"]):
                continue
            owners.append(txt)

    # 📍 ADDRESS extraction
    for td in soup.select("td"):
        t = td.get_text(" ", strip=True)

        if any(s in t.upper() for s in [" ST", " RD", " AVE", " DR", " LN", " BLVD", " CT"]):
            address = t
            break

    return owners, address, raw_text


def run():
    establish_session()

    cases = get_cases()
    print(f"\n🎯 Matches found: {len(cases)}")

    final = []

    for c in cases:
        print(f"🔍 Fetching details: {c['caseNumber']}")

        owners, address, raw = get_details(c["caseID"])

        # 🔥 TEMP: print raw to inspect surplus
        print(f"RAW: {raw[:200]}...\n")

        final.append({
            "caseNumber": c["caseNumber"],
            "saleDate": c["saleDate"],
            "filedDate": c["filedDate"],
            "address": address,
            "owners": ", ".join(owners)
        })

        time.sleep(0.5)

    with open("lee_v2_output.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "caseNumber", "saleDate", "filedDate", "address", "owners"
        ])
        writer.writeheader()
        writer.writerows(final)

    print("\n✅ DONE — file saved: lee_v2_output.csv")


if __name__ == "__main__":
    run()