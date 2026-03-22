import requests
from bs4 import BeautifulSoup
import time
import csv

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/details"

CSV_FILE = "lee_cases_output.csv"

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


def clean_money(val):
    return float(val.replace("$", "").replace(",", "").strip())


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

    print(f"📁 Writing to: {CSV_FILE}")

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # HEADER ROW (your exact format)
        writer.writerow([
            "Case ID",
            "Case Number",
            "Filed Date",
            "Minimum Opening Bid",
            "Parcel",
            "Sale Date",
            "Surplus",
            "Party Name",
            "Party Role",
            "Street",
            "City",
            "State",
            "Zip",
            "Country"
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

                case_number = cols[2]
                filed_date = cols[3]
                parcel = cols[5]
                sale_date = cols[6]
                surplus = cols[7]
                status = cols[1]

                try:
                    surplus_value = clean_money(surplus)
                except:
                    continue

                # ✅ FILTER ≥ 25K
                if (
                    status == "ACTIVE - SOLD BIDDER"
                    and sale_date == "01/13/2026"
                    and surplus_value >= 25000
                ):
                    print(f"✅ MATCH: {case_number} | {surplus}")

                    # get correct hidden value
                    input_tag = r.find("input")
                    if not input_tag:
                        continue

                    value = input_tag.get("value")

                    details = session.post(
                        DETAILS_URL,
                        headers=HEADERS,
                        data={
                            "caseId": value,
                            "isPublic": "1"
                        }
                    )

                    print("DETAIL STATUS:", details.status_code)

                    if details.status_code != 200:
                        continue

                    soup_details = BeautifulSoup(details.text, "html.parser")
                    party_rows = soup_details.select("table.table-public tr")

                    for prow in party_rows:
                        tds = prow.find_all("td")
                        if len(tds) < 7:
                            continue

                        pdata = [td.get_text(strip=True) for td in tds]

                        writer.writerow([
                            case_id,
                            case_number,
                            filed_date,
                            "",  # min bid not present
                            parcel,
                            sale_date,
                            surplus,
                            pdata[0],  # name
                            pdata[1],  # role
                            pdata[2],  # street
                            pdata[3],  # city
                            pdata[4],  # state
                            pdata[5],  # zip
                            pdata[6]   # country
                        ])

            page += 1
            time.sleep(1)


if __name__ == "__main__":
    run()