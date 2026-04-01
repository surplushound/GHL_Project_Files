import requests
from bs4 import BeautifulSoup
import os
import re
from datetime import datetime, timedelta

# ==============================
# CONFIG
# ==============================
BASE_URL = "https://lee.realtdm.com"
LIST_URL = f"{BASE_URL}/public/cases/list"
DETAIL_URL = f"{BASE_URL}/public/cases/getCaseDetail"

TARGET_DATE = None  # will be set in loop
MIN_SURPLUS = 25000

OUTPUT_DIR = "output_lee"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==============================
# SESSION
# ==============================
session = requests.Session()

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE_URL,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

# ==============================
# HELPERS (UNCHANGED STYLE)
# ==============================
def parse_money(val):
    if not val:
        return 0
    val = re.sub(r"[^\d.]", "", val)
    try:
        return float(val)
    except:
        return 0


def download_pdf(case_number, doc):
    url = BASE_URL + doc.get("href")

    case_dir = os.path.join(OUTPUT_DIR, case_number)
    os.makedirs(case_dir, exist_ok=True)

    filename = doc.text.strip().replace(" ", "_") + ".pdf"
    path = os.path.join(case_dir, filename)

    try:
        r = session.get(url, headers=HEADERS)
        if r.status_code == 200:
            with open(path, "wb") as f:
                f.write(r.content)
            print(f"📄 Saved PDF: {filename}")
    except Exception as e:
        print(f"❌ PDF error: {e}")


# ==============================
# WARMUP (KEEP STATEFUL FLOW)
# ==============================
def warmup():
    print("🔄 Warming session...")
    r = session.get(f"{BASE_URL}/public/cases/search", headers=HEADERS)
    print("Warmup status:", r.status_code)


# ==============================
# ORIGINAL PAYLOAD (RESTORED)
# ==============================
def get_cases(page):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",

        "filterFiltered": "1",  # ✅ ONLY enforced fix
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",

        # 🔁 YOUR ORIGINAL (unchanged)
        "filterBalanceType": "surplus_without_pending_claim",

        # 🔁 ORIGINAL DATE VAR
        "filterSaleDateStart": TARGET_DATE,
        "filterSaleDateStop": TARGET_DATE,
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        print("❌ Request failed:", res.status_code)
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    return soup.select("tr.load-case")


# ==============================
# DETAIL FETCH (UNCHANGED STYLE)
# ==============================
def get_case_detail(case_number):
    payload = {
        "caseNumber": case_number
    }

    res = session.post(DETAIL_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    docs = soup.select("a[href*='document']")

    return docs


# ==============================
# MAIN LOOP (YOUR STYLE)
# ==============================
def process_date(date_str):
    global TARGET_DATE
    TARGET_DATE = date_str

    print(f"\n### DATE: {date_str} ###")

    page = 1
    found = False

    while True:
        print(f"--- Page {page} ---")

        rows = get_cases(page)

        if not rows:
            if page == 1:
                print("No rows found — moving to next date")
            break

        print(f"ROWS FOUND: {len(rows)}")
        found = True

        for row in rows:
            try:
                case_number = row.get("data-case-number")
                cells = row.find_all("td")

                surplus = parse_money(cells[5].text)

                if surplus < MIN_SURPLUS:
                    continue

                print(f"✅ CASE: {case_number} | ${surplus:,.2f}")

                docs = get_case_detail(case_number)
                print(f"   📎 DOCS FOUND: {len(docs)}")

                for doc in docs:
                    name = doc.text.lower()

                    if "surplus" in name:
                        download_pdf(case_number, doc)

            except Exception as e:
                print("⚠️ Row error:", e)

        page += 1

    return found


# ==============================
# DATE LOOP (UNCHANGED STYLE)
# ==============================
def run_range(start, end):
    current = start
    any_found = False

    while current <= end:
        date_str = current.strftime("%m/%d/%Y")

        if process_date(date_str):
            any_found = True

        current += timedelta(days=1)

    if not any_found:
        print("⚠️ No results collected — check filters")


# ==============================
# RUN
# ==============================
if __name__ == "__main__":
    warmup()

    start = datetime(2026, 1, 1)
    end = datetime(2026, 3, 27)

    run_range(start, end)