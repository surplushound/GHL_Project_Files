import requests
from bs4 import BeautifulSoup
import time
import csv
import os

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PDF_URL = f"{BASE}/public/cases/viewDocument"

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


def format_date(date_str):
    # 01/13/2026 → 2026-01-13
    m, d, y = date_str.split("/")
    return f"{y}-{m.zfill(2)}-{d.zfill(2)}"


def run():
    print("🔌 Starting session...")

    session.get(BASE, headers=HEADERS)
    time.sleep(1)

    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # warm-up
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

        res = session.post(LIST_URL, headers=HEADERS, data={
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "sectionRouteCode": "",
            "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterSaleDateStart": "01/13/2026",
            "filterSaleDateStop": "01/13/2026",
            "filterBalanceType": "surplusWithoutPendingClaim"
        })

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
            status = cols[1]

            try:
                surplus_val = clean_money(surplus)
            except:
                continue

            if not (
                status == "ACTIVE - SOLD BIDDER"
                and sale_date == "01/13/2026"
                and surplus_val >= 25000
            ):
                continue

            print(f"✅ MATCH: {case_number} | {surplus}")

            # folder per sale date
            sale_folder = f"output/{format_date(sale_date)}"
            pdf_folder = f"{sale_folder}/pdfs"

            os.makedirs(pdf_folder, exist_ok=True)

            csv_path = f"{sale_folder}/{format_date(sale_date)}.csv"

            # create csv if not exists
            write_header = not os.path.exists(csv_path)

            with open(csv_path, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)

                if write_header:
                    writer.writerow([
                        "Case ID", "Case Number", "Filed Date", "Parcel",
                        "Sale Date", "Surplus",
                        "Party Name", "Party Role",
                        "Street", "City", "State", "Zip", "Country"
                    ])

                # 🔹 correct caseId
                value = r.find("input")["value"]

                # 🔹 PARTIES
                p_res = session.post(PARTIES_URL, headers=HEADERS, data={
                    "caseId": value,
                    "isPublic": "1",
                    "sectionRouteCode": "",
                    "pageNumber": "1",
                    "pageSize": "100"
                })

                if p_res.status_code == 200:
                    soup_p = BeautifulSoup(p_res.text, "html.parser")
                    party_rows = soup_p.select("table.table-public tr")

                    for prow in party_rows:
                        tds = prow.find_all("td")
                        if len(tds) < 7:
                            continue

                        pdata = [td.get_text(strip=True) for td in tds]

                        writer.writerow([
                            case_id,
                            case_number,
                            filed_date,
                            parcel,
                            sale_date,
                            surplus,
                            pdata[0],
                            pdata[1],
                            pdata[2],
                            pdata[3],
                            pdata[4],
                            pdata[5],
                            pdata[6]
                        ])

                # 🔹 DOCUMENTS
                d_res = session.post(DOCS_URL, headers=HEADERS, data={
                    "caseId": value,
                    "isPublic": "1",
                    "sectionRouteCode": "",
                    "pageNumber": "1",
                    "pageSize": "100"
                })

                if d_res.status_code == 200:
                    soup_d = BeautifulSoup(d_res.text, "html.parser")
                    doc_rows = soup_d.select("table.table-public tr")

                    for i, drow in enumerate(doc_rows):
                        tds = drow.find_all("td")
                        if len(tds) < 4:
                            continue

                        btn = tds[3].find(attrs={"value": True})
                        if not btn:
                            continue

                        doc_id = btn["value"]

                        pdf = session.post(PDF_URL, headers=HEADERS, data={
                            "documentId": doc_id,
                            "isPublic": "1"
                        })

                        if pdf.status_code == 200 and "pdf" in pdf.headers.get("Content-Type", ""):
                            filename = f"{pdf_folder}/{case_number}_{doc_id}.pdf"

                            with open(filename, "wb") as pf:
                                pf.write(pdf.content)

                            print("📄 Saved:", filename)

        page += 1
        time.sleep(1)


if __name__ == "__main__":
    run()