import requests
from bs4 import BeautifulSoup
import time
import csv
import os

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

CSV_HEADERS = [
    "Case ID",
    "Case Number",
    "Filed Date",
    "Parcel",
    "Sale Date",
    "Surplus",
    "Owner Name",
    "Street",
    "City",
    "State",
    "Zip",
    "Country"
]


def get_folder(sale_date):
    folder = sale_date.replace("/", "-")
    path = os.path.join(os.getcwd(), folder)
    os.makedirs(path, exist_ok=True)
    return path


def is_real_person(name):
    name = name.upper()

    bad_words = [
        "LLC", "INC", "CORP", "COMPANY", "CO.", "BANK",
        "TRUST", "FBO", "ESTATE", "HOLDINGS", "GROUP"
    ]

    return not any(word in name for word in bad_words)


def run():
    print("🔌 Starting session...")

    # 🔹 SESSION INIT (CRITICAL ORDER)
    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # 🔹 WARM-UP (filterFiltered = 0)
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "0",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplus_without_pending_claim"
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
            "filterBalanceType": "surplus_without_pending_claim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        print("Status:", res.status_code)

        if res.status_code != 200:
            print("❌ Failed")
            print(res.text[:300])
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")
        print("ROWS:", len(rows))

        if not rows:
            print("✅ Done")
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]

            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]
            filed_date = cols[3]
            parcel = cols[5]
            sale_date = cols[6]
            surplus = cols[7]

            # 🔹 INLINE $25K FILTER
            try:
                amount = float(surplus.replace("$", "").replace(",", "").strip())
            except:
                continue

            if amount < 25000:
                continue

            print("✅ MATCH:", case_number, "|", surplus)

            folder = get_folder(sale_date)
            csv_path = os.path.join(folder, "lee_cases_output.csv")

            # 🔹 DETAILS REQUEST
            details = session.post(
                DETAILS_URL,
                headers=HEADERS,
                data={
                    "caseId": case_id,
                    "isPublic": "1",
                    "pageNumber": "1",
                    "pageSize": "100"
                }
            )

            print("DETAIL STATUS:", details.status_code)

            if details.status_code != 200:
                continue

            soup_d = BeautifulSoup(details.text, "html.parser")
            party_rows = soup_d.select("table.table-public tr")

            with open(csv_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)

                if os.stat(csv_path).st_size == 0:
                    writer.writerow(CSV_HEADERS)

                for pr in party_rows:
                    tds = pr.find_all("td")

                    if len(tds) < 7:
                        continue

                    name_tag = tds[0]

                    # 🔹 FULL NAME (tooltip-safe)
                    name = name_tag.get("title") or name_tag.get_text(strip=True)

                    role = tds[1].get_text(strip=True)

                    # 🔹 OWNER ONLY
                    if role != "OWNER":
                        continue

                    # 🔹 REAL PEOPLE ONLY
                    if not is_real_person(name):
                        continue

                    street = tds[2].get_text(strip=True)
                    city = tds[3].get_text(strip=True)
                    state = tds[4].get_text(strip=True)
                    zip_code = tds[5].get_text(strip=True)
                    country = tds[6].get_text(strip=True)

                    writer.writerow([
                        case_id,
                        case_number,
                        filed_date,
                        parcel,
                        sale_date,
                        surplus,
                        name,
                        street,
                        city,
                        state,
                        zip_code,
                        country
                    ])

            # 🔹 SAFE PDF ATTEMPT (non-breaking)
            try:
                pdf_url = f"{BASE}/public/cases/document?caseId={case_id}"
                pdf_res = session.get(pdf_url, headers=HEADERS)

                if pdf_res.status_code == 200 and b"%PDF" in pdf_res.content[:10]:
                    pdf_file = os.path.join(folder, f"{case_number}.pdf")
                    with open(pdf_file, "wb") as pf:
                        pf.write(pdf_res.content)
                    print("📄 PDF saved:", case_number)
            except:
                pass

        page += 1
        time.sleep(1.2)


if __name__ == "__main__":
    run()