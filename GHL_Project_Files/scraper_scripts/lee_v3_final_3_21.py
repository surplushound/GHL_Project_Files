import requests
from bs4 import BeautifulSoup
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/dspCaseParties"

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": f"{BASE}/public/cases",   # 🔥 FIXED
    "X-Requested-With": "XMLHttpRequest",
    "Connection": "keep-alive"
}


def run():
    print("🔌 Establishing session...")

    # 🔹 establish cookies/session
    session.get(BASE, headers=HEADERS)
    time.sleep(2)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(2)

    # 🔹 warm-up request
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "filterClear": "false",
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

    time.sleep(2)

    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "filterClear": "false",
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
            cols = [c.get_text(strip=True) for c in r.find_all("td")]

            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]
            parcel = cols[5]
            sale_date = cols[6]
            surplus = cols[7]
            status = cols[1]

            if (
                status == "ACTIVE - SOLD BIDDER"
                and sale_date == "01/13/2026"
                and surplus != "$0.00"
            ):
                print("\n✅ MATCH:", case_number, "|", surplus)

                # 🔹 DETAILS REQUEST (PARTIES)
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

                if details.status_code != 200:
                    continue

                # 🔹 PARSE PARTY TABLE
                soup_details = BeautifulSoup(details.text, "html.parser")
                party_rows = soup_details.select("tr")

                owners = []

                for row in party_rows:
                    tds = row.find_all("td")
                    if len(tds) < 7:
                        continue

                    cols_p = [td.get_text(strip=True) for td in tds]

                    name = cols_p[0]
                    role = cols_p[1]

                    if role == "OWNER":
                        street = cols_p[2]
                        city = cols_p[3]
                        state = cols_p[4]
                        zip_code = cols_p[5]

                        full_address = f"{street}, {city}, {state} {zip_code}"
                        owners.append((name, full_address))

                # 🔹 OUTPUT
                print("CASE ID:", case_id)
                print("PARCEL:", parcel)

                if owners:
                    print("OWNERS:")
                    for o in owners:
                        print(" -", o[0], "|", o[1])
                else:
                    print("OWNERS: None found")

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()