import requests
from bs4 import BeautifulSoup
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"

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


def run():
    print("🔌 Establishing session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # 🔥 EXACT ORIGINAL WARMUP
    res = session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "0",
        "isPublic": "1"
    })

    print("Warm-up status:", res.status_code)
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
            
        }
          
        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print(f"Status: {res.status_code}")

        if res.status_code != 200:
            print("❌ Failed")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")
        print(f"ROWS: {len(rows)}")
        
        if not rows:
            print("✅ No more rows")
            break

        for r in rows:
            cols = [c.text.strip() for c in r.find_all("td")]
            print(cols)

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()