import requests
from bs4 import BeautifulSoup
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "X-Requested-With": "XMLHttpRequest"
}


def run():
    print("🔌 Starting locked session...")

    # 🔒 SESSION INIT (DO NOT CHANGE)
    session.get(BASE, headers=HEADERS)
    time.sleep(2)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(2)

    warm=session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    print("warm-up status:", warm.status_code)
    time.sleep(2)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")
        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "0",   # ✅ MUST be 0
            "isPublic": "1"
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
            cols = [c.text.strip() for c in r.find_all("td")]
            print(cols)

        page += 1
        time.sleep(2)


if __name__ == "__main__":
    run()