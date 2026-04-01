import requests
from bs4 import BeautifulSoup
import time
import os
import re

# ---------------- CONFIG ---------------- #

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DOC_URL = f"{BASE}/public/cases/dspCaseDocuments"
VIEW_URL = f"{BASE}/lee/public/documents/view"

TARGET_DATE_START = "01/13/2026"
TARGET_DATE_END = "01/13/2026"

# ---------------------------------------- #

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest",
}

os.makedirs("pdfs", exist_ok=True)

# ---------------------------------------- #
# 🔽 PDF DOWNLOAD
# ---------------------------------------- #
def download_pdf(document_id, case_id, case_number):
    res = session.post(VIEW_URL, headers=HEADERS, data={
        "documentId": document_id,
        "caseId": case_id
    }, stream=True)

    # Direct PDF
    if "application/pdf" in res.headers.get("Content-Type", ""):
        path = f"pdfs/{case_number}_{document_id}.pdf"
        with open(path, "wb") as f:
            for chunk in res.iter_content(1024):
                f.write(chunk)
        print(f"📄 PDF saved: {path}")
        return

    # JSON redirect → actual PDF
    try:
        data = res.json()
        url = data.get("url") or data.get("downloadUrl")

        if url:
            pdf = session.get(url)
            path = f"pdfs/{case_number}_{document_id}.pdf"
            with open(path, "wb") as f:
                f.write(pdf.content)
            print(f"📄 PDF saved via URL: {path}")
    except:
        print(f"❌ PDF failed: {document_id}")

# ---------------------------------------- #
# 🔽 GET DOCUMENT IDS (SURPLUS LETTER ONLY)
# ---------------------------------------- #
def get_documents(case_id):
    res = session.post(DOC_URL, headers=HEADERS, data={
        "caseId": case_id,
        "isPublic": "1",
        "pageNumber": "1",
        "pageSize": "100"
    })

    soup = BeautifulSoup(res.text, "html.parser")
    rows = soup.select("tr")

    doc_ids = []

    for r in rows:
        text = r.get_text(" ", strip=True).upper()

        # 🔥 TARGET: SURPLUS LETTER / CLAIM FORM
        if (
            "SURPLUS" in text and
            ("LETTER" in text or "CLAIM" in text)
        ):
            link = r.find("a")
            if link and "onclick" in str(link):
                match = re.search(r"(\d+)", str(link))
                if match:
                    doc_id = match.group(1)
                    doc_ids.append(doc_id)
                    print(f"   📎 Found doc: {doc_id} | {text[:60]}")

    return doc_ids

# ---------------------------------------- #
# 🔽 MAIN RUNNER
# ---------------------------------------- #
def run():
   print("🔌 Starting collector...")

# 🔥 FORCE HEADERS ON SESSION (CRITICAL)
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive"
})

# STEP 1: hit homepage
r1 = session.get(BASE)
print("GET BASE:", r1.status_code)
time.sleep(1)

# STEP 2: hit list page (VERY IMPORTANT)
r2 = session.get(LIST_URL)
print("GET LIST:", r2.status_code)
time.sleep(1)

# STEP 3: warm-up POST
res = session.post(LIST_URL, data={
    "filterPageNumber": "1",
    "filterCasesPerPage": "20",
    "filterFiltered": "0",
    "isPublic": "1"
})

print("Warm-up status:", res.status_code)
print("Cookies now:", session.cookies.get_dict())
time.sleep(1)

# START PAGING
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
            "filterSaleDateStart": TARGET_DATE_START,
            "filterSaleDateStop": TARGET_DATE_END,
            "filterBalanceType": "surplus_without_pending_claim",
            "filterAmountMin": "25000"
}

        ajax_headers = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest",
    "Sec-Fetch-Mode": "cors",
}

        print("Status:", res.status_code)
        print("Contains rows:", "load-case" in res.text)

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            print("✅ Done collecting")
            break

        for r in rows:
            cols = [c.get_text(strip=True) for c in r.find_all("td")]
            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2]
            sale_date = cols[6]
            surplus = cols[7]
            status = cols[1]

            # 🔥 MATCH FILTER
            if (
                status == "ACTIVE - SOLD BIDDER"
                and sale_date == TARGET_DATE_START
                and surplus != "$0.00"
            ):
                print(f"\n✅ MATCH {case_number} | {surplus}")

                doc_ids = get_documents(case_id)

                for doc_id in doc_ids:
                    download_pdf(doc_id, case_id, case_number)

        page += 1
        time.sleep(1)

# ---------------------------------------- #

if __name__ == "__main__":
    run()