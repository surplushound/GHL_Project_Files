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

# Filters out LLCs, Trusts, and Corps to keep the list human-only
def is_real_person(name):
    name = name.upper()
    exclude = ["LLC", "INC", "CORP", "TRUST", "LTD", "COMPANY", "CO.", 
               "BANK", "ASSOCIATION", "ESTATE", "HOLDINGS", "GROUP", "FBO"]
    return not any(word in name for word in exclude)

def to_proper_case(text):
    return text.strip().title()

session = requests.Session()
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}

def run():
    print(f"🚀 Initializing scraper for {TARGET_DATE}...")
    session.get(BASE, headers=HEADERS)
    session.get(LIST_URL, headers=HEADERS)
    
    # Warm-up to bypass 403 blocks
    session.post(LIST_URL, headers=HEADERS, data={
        "filterPageNumber": "1", "filterCasesPerPage": "100", "filterFiltered": "0", "isPublic": "1",
        "filterSaleDateStart": TARGET_DATE, "filterSaleDateStop": TARGET_DATE,
        "filterBalanceType": "surplusWithoutPendingClaim"
    })

    page = 1
    while True:
        print(f"--- Processing Page {page} ---")
        payload = {
            "filterPageNumber": str(page), "filterCasesPerPage": "100", "filterFiltered": "1", "isPublic": "1",
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterSaleDateStart": TARGET_DATE, "filterSaleDateStop": TARGET_DATE,
            "filterBalanceType": "surplusWithoutPendingClaim"
        }
        
        res = session.post(LIST_URL, headers=HEADERS, data=payload)
        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")
        if not rows: break

        for r in rows:
            cols = [td.get_text(strip=True) for td in r.find_all("td")]
            if len(cols) < 8: continue
            
            surplus_str = cols[7]
            # Convert "$103,764.93" to 103764.93
            surplus_val = float(surplus_str.replace("$", "").replace(",", "").strip())

            if surplus_val >= MIN_SURPLUS:
                case_num = cols[2]
                internal_id = r.find("input")["value"] if r.find("input") else r.get("data-caseid")
                
                # Setup Folders: output/01-13-2026/
                folder_path = os.path.join("output", TARGET_DATE.replace("/", "-"))
                pdf_path = os.path.join(folder_path, "pdfs")
                os.makedirs(pdf_path, exist_ok=True)
                
                csv_file = os.path.join(folder_path, "lee_ghl_ready.csv")
                write_header = not os.path.exists(csv_file)

                # Party Extraction
                p_res = session.post(PARTIES_URL, headers=HEADERS, data={"caseId": internal_id, "isPublic": "1", "pageSize": "100"})
                if p_res.status_code == 200:
                    p_soup = BeautifulSoup(p_res.text, "html.parser")
                    with open(csv_file, "a", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        if write_header:
                            writer.writerow(["First Name", "Last Name", "Case Number", "Surplus", "Address", "City", "State", "Zip"])
                        
                        for prow in p_soup.select("table tr"):
                            p_cols = [td.get_text(strip=True) for td in prow.find_all("td")]
                            if len(p_cols) >= 6 and p_cols[1] == "OWNER":
                                raw_name = p_cols[0]
                                if is_real_person(raw_name):
                                    name_parts = raw_name.split()
                                    first = to_proper_case(name_parts[0])
                                    last = to_proper_case(" ".join(name_parts[1:])) if len(name_parts) > 1 else ""
                                    writer.writerow([first, last, case_num, surplus_str, p_cols[2], p_cols[3], p_cols[4], p_cols[5]])
                                    print(f"💰 Match: {first} {last} - ${surplus_str}")

                # PDF Extraction
                d_res = session.post(DOCS_URL, headers=HEADERS, data={"caseId": internal_id, "isPublic": "1", "pageSize": "100"})
                if d_res.status_code == 200:
                    d_soup = BeautifulSoup(d_res.text, "html.parser")
                    for drow in d_soup.select("table tr"):
                        btn = drow.find(attrs={"value": True})
                        if btn:
                            doc_id, doc_name = btn["value"], drow.find_all("td")[0].text.strip().replace(" ", "_")
                            if any(w in doc_name.upper() for w in ["SURPLUS", "REPORT", "JUDGMENT"]):
                                pdf = session.post(PDF_URL, headers=HEADERS, data={"documentId": doc_id, "isPublic": "1"})
                                if pdf.status_code == 200:
                                    with open(os.path.join(pdf_path, f"{case_num}_{doc_name}.pdf"), "wb") as pf:
                                        pf.write(pdf.content)
        page += 1
        time.sleep(1.5)
    print("✅ Run complete. Check the 'output' folder.")

if __name__ == "__main__":
    run()