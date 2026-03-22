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

    # Warm-up
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",
        "filterBalanceType": "surplusWithoutPendingClaim"
    })

    time.sleep(1)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "sectionRouteCode": "",
            "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterPartyName": "",
            "filterCaseNumber": "",
            "filterParcelNumber": "",
            "filterAppNumber": "",
            "filterCertNumber": "",
            "filterPropAddress": "",
            "filterSaleDateStart": "01/13/2026",
            "filterSaleDateStop": "01/13/2026",
            "filterBalanceType": "surplusWithoutPendingClaim"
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

            case_id = r.get("data-caseid")

            status = cols[1]
            sale_date = cols[6]
            surplus = cols[7]

            if (
                status == "ACTIVE - SOLD BIDDER"
                and sale_date == "01/13/2026"
                and surplus != "$0.00"
            ):
                value = r.find("input")["value"].split("|")[0]   # ⭐ ADD THIS LINE

                print("✅ MATCH:", cols)
                print("CASE ID:", case_id)

                HEADERS["Referer"] = f"{BASE}/public/cases"

                details = session.post(
                    f"{BASE}/public/cases/dspCaseParties",
                    headers=HEADERS,
                    data={
                        "caseId": case_id,
                        "isPublic": "1",
                        "sectionRouteCode": "",
                        "pageNumber": "1",
                        "pageSize": "100"
                    }
                )

                print("DETAILS STATUS:", details.status_code)
                print(details.text)

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()