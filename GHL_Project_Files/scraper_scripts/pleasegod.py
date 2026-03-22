import requests
from bs4 import BeautifulSoup
import time
import csv

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/dspCaseParties"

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

    # 🔹 CSV setup
    with open("lee_surplus_deals.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "Case Number",
            "Case ID",
            "Parcel",
            "Sale Date",
            "Surplus",
            "Owner Name",
            "Owner Address"
        ])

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

                if len(cols) < 8:
                    continue

                case_id = r.get("data-caseid")

                status = cols[1]
                case_number = cols[2]
                parcel = cols[5]
                sale_date = cols[6]
                surplus = cols[7]

                surplus_value = float(surplus.replace("$", "").replace(",", ""))

                if (
                    status == "ACTIVE - SOLD BIDDER"
                    and sale_date == "01/13/2026"
                    and surplus_value >= 25000
                ):
                    print("✅ MATCH:", case_number, "|", surplus)

                    # 🔹 DETAILS
                    details = session.post(
                        DETAILS_URL,
                        headers=HEADERS,
                        data={
                            "caseID": case_id,
                            "isPublic": "1",
                            "sectionRouteCode": "",
                            "pageNumber": "1",
                            "pageSize": "100"
                        }
                    )

                    if details.status_code != 200:
                        continue

                    soup_details = BeautifulSoup(details.text, "html.parser")
                    party_rows = soup_details.find_all("tr")

                    for row in party_rows:
                        tds = row.find_all("td")
                        if len(tds) < 7:
                            continue

                        cols_p = [td.get_text(strip=True) for td in tds]

                        if cols_p[1] == "OWNER":
                            full_address = f"{cols_p[2]}, {cols_p[3]}, {cols_p[4]} {cols_p[5]}"

                            writer.writerow([
                                case_number,
                                case_id,
                                parcel,
                                sale_date,
                                surplus,
                                cols_p[0],
                                full_address
                            ])

            page += 1
            time.sleep(1)


if __name__ == "__main__":
    run()