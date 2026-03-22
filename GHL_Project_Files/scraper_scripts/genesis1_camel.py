import requests
from bs4 import BeautifulSoup
import time
import csv
import os

# --- CONFIGURATION ---
BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DOCS_URL = f"{BASE}/public/cases/dspCaseDocuments"
PDF_URL = f"{BASE}/public/cases/viewDocument"
TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000

session = requests.Session()
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}

def clean_money(val):
    try:
        return float(val.replace("$", "").replace(",", "").strip())
    except:
        return 0.0

def run():
    print("🔌 Establishing secure session...")
    # Step 1: Human-like handshake
    session.get(BASE, headers=HEADERS)
    time.sleep(1)
    session.get(LIST_URL, headers=HEADERS)
    
    # Step 2: Warm-up POST to initialize server-side filters
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1",
        "filterCasesPerPage": "100",
        "filterFiltered": "0",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
        "filterBalanceType": "surplusWithoutPendingClaim"
    })
    time.sleep(1)

    # Step 3: Iterate through results
    page = 1
    while True:
        print(f"\n--- Processing Page {page} ---")
        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterSaleDateStart": TARGET_DATE,
            "filterSaleDateStop": TARGET_DATE,
            "filterBalanceType": "surplusWithoutPendingClaim"
        }
        
        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        if res.status_code != 200:
            print(f"❌ Failed to retrieve list (Status {res.status_code})")
            break
            
        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")
        if not rows:
            print("✅ No more matching cases found.")
            break

        for r in rows:
            cols = [td.get_text(strip=True) for td in r.find_all("td")]
            if len(cols) < 8: continue
            
            case_id = r.get("data-caseid")
            internal_value = r.find("input")["value"] if r.find("input") else case_id
            case_num = cols[2]
            sale_date = cols[6]
            surplus_str = cols[7]
            surplus_val = clean_money(surplus_str)

            if surplus_val >= MIN_SURPLUS:
                print(f"💰 Match found: {case_num} (${surplus_str})")
                
                # Create Folder Structure
                folder_date = sale_date.replace("/", "-")
                base_dir = os.path.join("output", folder_date)
                pdf_dir = os.path.join(base_dir, "pdfs")
                os.makedirs(pdf_dir, exist_ok=True)
                
                csv_path = os.path.join(base_dir, f"lee_ghl_ready_{folder_date}.csv")
                write_header = not os.path.exists(csv_path)

                # Fetch Parties
                p_res = session.post(PARTIES_URL, headers=HEADERS, data={"caseId": internal_value, "isPublic": "1", "pageSize": "100"})
                if p_res.status_code == 200:
                    p_soup = BeautifulSoup(p_res.text, "html.parser")
                    with open(csv_path, "a", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        if write_header:
                            writer.writerow(["Case ID", "Case Number", "Parcel", "Sale Date", "Surplus", "Name", "Role", "Address", "City", "State", "Zip"])
                        
                        for prow in p_soup.select("table tr"):
                            p_cols = [td.get_text(strip=True) for td in prow.find_all("td")]
                            if len(p_cols) >= 6 and p_cols[1] == "OWNER":
                                writer.writerow([case_id, case_num, cols[5], sale_date, surplus_str] + p_cols[:6])

                # Fetch and Download PDFs
                d_res = session.post(DOCS_URL, headers=HEADERS, data={"caseId": internal_value, "isPublic": "1", "pageSize": "100"})
                if d_res.status_code == 200:
                    d_soup = BeautifulSoup(d_res.text, "html.parser")
                    for drow in d_soup.select("table tr"):
                        btn = drow.find(attrs={"value": True})
                        if btn:
                            doc_id = btn["value"]
                            doc_name = drow.find_all("td")[0].text.strip().replace(" ", "_")
                            pdf = session.post(PDF_URL, headers=HEADERS, data={"documentId": doc_id, "isPublic": "1"})
                            if pdf.status_code == 200 and "pdf" in pdf.headers.get("Content-Type", ""):
                                file_path = os.path.join(pdf_dir, f"{case_num}_{doc_name}.pdf")
                                with open(file_path, "wb") as pf:
                                    pf.write(pdf.content)
                                print(f"  📄 Saved: {doc_name}")

        page += 1
        time.sleep(1.2)

if __name__ == "__main__":
    run()