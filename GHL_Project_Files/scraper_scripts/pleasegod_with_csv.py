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


def split_name(full_name):
    parts = full_name.strip().split()
    if len(parts) == 1:
        return parts[0], ""
    return parts[0], " ".join(parts[1:])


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

    with open("lee_ghl_ready.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # 🔹 EXACT COLUMN STRUCTURE
        writer.writerow([
            "Case ID",
            "Case Number",
            "Filed Date",
            "Minimum Opening Bid",
            "Parcel",
            "Sale Date",
            "Surplus",
            "First Name",
            "Last Name",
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

                if len(cols) < 8:
                    continue

                case_id = r.get("data-caseid")
                case_number = cols[2]
                filed_date = cols[3]
                parcel = cols[5]
                sale_date = cols[6]
                surplus = cols[7]

                # 🔹 DETAILS
                details = session.post(
                    DETAILS_URL,
                    headers=HEADERS,
                    data={
                        "caseId": case_id,
                        "isPublic": "1",
                        "sectionRouteCode": "",
                        "pageNumber": "1",
                        "pageSize": "100"
                    }
                )

                if details.status_code != 200:
                    continue

                soup_details = BeautifulSoup(details.text, "html.parser")

                for row in soup_details.find_all("tr"):
                    tds = row.find_all("td")

                    if len(tds) < 7:
                        continue

                    cols_p = [td.get_text(strip=True) for td in tds]

                    full_name = cols_p[0]
                    role = cols_p[1]

                    first_name, last_name = split_name(full_name)

                    writer.writerow([
                        case_id,
                        case_number,
                        filed_date,
                        "",  # Minimum Opening Bid (placeholder)
                        parcel,
                        sale_date,
                        surplus,
                        first_name,
                        last_name,
                        role,
                        cols_p[2],  # Street
                        cols_p[3],  # City
                        cols_p[4],  # State
                        cols_p[5],  # Zip
                        cols_p[6]   # Country
                    ])

            page += 1
            time.sleep(1)


if __name__ == "__main__":
    run()