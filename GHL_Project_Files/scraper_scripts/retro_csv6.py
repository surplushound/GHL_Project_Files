import requests
from bs4 import BeautifulSoup
import time
import csv
import os

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000

CSV_FILE = "lee_cases_output.csv"

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}


def clean_money(val):
    return float(val.replace("$", "").replace(",", "").strip())


def setup_csv():
    if os.path.exists(CSV_FILE):
        os.remove(CSV_FILE)

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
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


def save_row(row):
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(row)


def get_parties(case_id):
    res = session.post(
        PARTIES_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1",
            "pageNumber": "1",
            "pageSize": "100"
        }
    )

    if res.status_code != 200:
        print("❌ PARTY FAIL:", case_id)
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    parties = []

    for row in soup.select("tr"):
        tds = row.find_all("td")

        if len(tds) < 7:
            continue

        cols = [td.get_text(strip=True) for td in tds]

        parties.append({
            "name": cols[0],
            "role": cols[1],
            "street": cols[2],
            "city": cols[3],
            "state": cols[4],
            "zip": cols[5],
            "country": cols[6]
        })

    return parties


def download_pdfs(case_id, case_number, sale_date):
    folder = sale_date.replace("/", "-")

    if not os.path.exists(folder):
        os.makedirs(folder)

    docs = session.post(
        DOCS_URL,
        headers=HEADERS,
        data={
            "caseId": case_id,
            "isPublic": "1",
            "pageNumber": "1",
            "pageSize": "100"
        }
    )

    print("DOC STATUS:", docs.status_code)

    if docs.status_code != 200:
        return

    soup = BeautifulSoup(docs.text, "html.parser")

    for a in soup.select("a"):
        href = a.get("href")

        if href and ".pdf" in href.lower():
            pdf_url = BASE + href
            filename = pdf_url.split("/")[-1]

            path = os.path.join(folder, f"{case_number}_{filename}")

            try:
                r = session.get(pdf_url, headers=HEADERS)
                if r.status_code == 200:
                    with open(path, "wb") as f:
                        f.write(r.content)
                    print("⬇ PDF:", filename)
                else:
                    print("❌ PDF FAIL:", r.status_code)
            except Exception as e:
                print("❌ PDF ERROR:", e)


def run():
    print("🔌 Starting session...")

    # ✅ STEP 1 — base
    r1 = session.get(BASE, headers=HEADERS)
    print("Base:", r1.status_code)
    time.sleep(1)

    # ✅ STEP 2 — list page
    r2 = session.get(LIST_URL, headers=HEADERS)
    print("List page:", r2.status_code)
    time.sleep(1)

    # ✅ STEP 3 — FULL warm-up (CRITICAL)
    warm = session.post(
        LIST_URL,
        headers=HEADERS,
        data={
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
            "filterSaleDateStart": TARGET_DATE,
            "filterSaleDateStop": TARGET_DATE,
            "filterBalanceType": "surplusWithoutPendingClaim"
        }
    )

    print("Warm-up:", warm.status_code)
    time.sleep(2)

    setup_csv()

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
            "filterSaleDateStart": TARGET_DATE,
            "filterSaleDateStop": TARGET_DATE,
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
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]

            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")

            status = cols[1]
            case_number = cols[2]
            filed_date = cols[3]
            parcel = cols[5]
            sale_date = cols[6]
            surplus = cols[7]

            try:
                surplus_val = clean_money(surplus)
            except:
                continue

            if (
                status == "ACTIVE - SOLD BIDDER"
                and sale_date == TARGET_DATE
                and surplus_val >= MIN_SURPLUS
            ):
                print("✅ MATCH:", case_number, "|", surplus)

                parties = get_parties(case_id)

                for p in parties:
                    save_row([
                        case_id,
                        case_number,
                        filed_date,
                        "",
                        parcel,
                        sale_date,
                        surplus,
                        p["name"],
                        p["role"],
                        p["street"],
                        p["city"],
                        p["state"],
                        p["zip"],
                        p["country"]
                    ])

                download_pdfs(case_id, case_number, sale_date)

        page += 1
        time.sleep(1)

    print("\n✅ DONE")


if __name__ == "__main__":
    run()