import requests
from bs4 import BeautifulSoup
import time
import csv
import os
from datetime import datetime

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/details"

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

CSV_HEADERS = [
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
]


def clean_money(val):
    return float(val.replace("$", "").replace(",", "").strip())


def get_folder(sale_date):
    folder = sale_date.replace("/", "-")
    path = os.path.join(os.getcwd(), folder)
    os.makedirs(path, exist_ok=True)
    return path


def run():
    print("🔌 Starting session...")

    # 🔹 SESSION ESTABLISHMENT (THIS IS CRITICAL)
    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # 🔹 WARM-UP (DO NOT REMOVE)
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "1",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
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
            "filterSaleDateStart": "01/13/2026",
            "filterSaleDateStop": "01/13/2026",
            "filterBalanceType": "surplusWithoutPendingClaim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print("Status:", res.status_code)

        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")
        print("ROWS:", len(rows))

        if not rows:
            print("✅ Done")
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

            if clean_money(surplus) < 25000:
                continue

            print("✅ MATCH:", case_number, "|", surplus)

            folder = get_folder(sale_date)
            csv_path = os.path.join(folder, "lee_cases_output.csv")

            # 🔹 GET CORRECT VALUE (IMPORTANT FIX)
            input_tag = r.find("input")
            value = input_tag["value"] if input_tag else case_id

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

            soup_d = BeautifulSoup(details.text, "html.parser")
            party_rows = soup_d.select("table.table-public tr")

            with open(csv_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)

                # write header if file new
                if os.stat(csv_path).st_size == 0:
                    writer.writerow(CSV_HEADERS)

                for pr in party_rows:
                    tds = pr.find_all("td")
                    if len(tds) < 7:
                        continue

                    data = [td.get_text(strip=True) for td in tds]

                    writer.writerow([
                        case_id,
                        case_number,
                        filed_date,
                        "",  # opening bid placeholder
                        parcel,
                        sale_date,
                        surplus,
                        data[0],
                        data[1],
                        data[2],
                        data[3],
                        data[4],
                        data[5],
                        data[6]
                    ])

            # 🔹 OPTIONAL PDF DOWNLOAD (SAFE PLACEHOLDER)
            # (Only works if endpoint exists — won't crash script)
            try:
                pdf_url = f"{BASE}/public/cases/document?caseId={value}"
                pdf_res = session.get(pdf_url, headers=HEADERS)

                if pdf_res.status_code == 200 and b"%PDF" in pdf_res.content[:10]:
                    pdf_file = os.path.join(folder, f"{case_number}.pdf")
                    with open(pdf_file, "wb") as pf:
                        pf.write(pdf_res.content)
                    print("📄 PDF saved:", case_number)
            except:
                pass

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()