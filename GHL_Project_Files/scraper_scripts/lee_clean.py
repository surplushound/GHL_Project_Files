import requests
from bs4 import BeautifulSoup
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"

MIN_SURPLUS = 1   # only real money

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}


def get_cases():
    print("🔌 Starting session...")

    # session setup
    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # warm-up
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    time.sleep(1)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "isPublic": "1",
            "filterCaseStatus": "144",

            # 🔥 CORRECT BALANCE TYPE
            "filterClaimStatus": "surplus_without_pending_claim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print(f"Status: {res.status_code}")

        if res.status_code != 200:
            print("❌ Blocked")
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

            case_number = cols[2].text.strip()
            filed_date = cols[3].text.strip()
            sale_date = cols[6].text.strip()

            surplus_text = cols[7].text.strip().replace("$", "").replace(",", "")

            try:
                surplus = float(surplus_text)
            except:
                continue

            # 🔥 ONLY REAL SURPLUS
            if surplus < MIN_SURPLUS:
                continue

            print(f"💰 {case_number} | filed: {filed_date} | sale: {sale_date} | ${surplus}")

        page += 1
        time.sleep(1)


def run():
    get_cases()


if __name__ == "__main__":
    run()