import requests
from bs4 import BeautifulSoup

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

    session.get(BASE)

    # warm-up WITH SAME FILTERS
    warm_payload = {
        "filterPageNumber": "1",
        "filterCasesPerPage": "20",
        "filterFiltered": "1",
        "filterClear": "false",
        "isPublic": "1",
        "filterCaseStatus": "144",
        "filterBalanceType": "surplus_without_pending_claim"
    }

    warm = session.post(LIST_URL, headers=HEADERS, data=warm_payload)
    print("Warm-up status:", warm.status_code)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "20",
            "filterFiltered": "1",
            "filterClear": "false",
            "isPublic": "1",
            "filterCaseStatus": "144",
            "filterBalanceType": "surplus_without_pending_claim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)

        print("Status:", res.status_code)

        if res.status_code != 200:
            print("❌ Failed")
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.find_all("tr")

        found = 0

        for row in rows:
            cols = [td.get_text(strip=True) for td in row.find_all("td")]

            if len(cols) >= 8 and cols[2].isdigit():
                print(cols)
                found += 1

        if found == 0:
            print("✅ No more rows")
            break

        page += 1


if __name__ == "__main__":
    run()