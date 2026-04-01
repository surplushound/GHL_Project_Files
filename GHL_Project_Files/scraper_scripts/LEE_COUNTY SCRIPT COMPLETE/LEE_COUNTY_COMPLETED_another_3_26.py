import requests
import time
import os
import csv
import re

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
PARTIES_URL = f"{BASE}/public/cases/dspCaseParties"
DETAIL_URL = f"{BASE}/public/cases/getCaseDetail"
DOC_URL = f"{BASE}/public/cases/getCaseDocuments"

OUTPUT_DIR = "output_lee"
os.makedirs(OUTPUT_DIR, exist_ok=True)

session = requests.Session()

HEADERS = {
    "Accept": "*/*",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "sec-ch-ua": '"Chromium";v="122", "Not(A:Brand";v="24", "Google Chrome";v="122"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

TARGET_DATE = "01/13/2026"
MIN_SURPLUS = 25000

OUTPUT_DIR = "cases_clean"
os.makedirs(OUTPUT_DIR, exist_ok=True)

CSV_PATH = os.path.join(OUTPUT_DIR, "results.csv")


def clean_filename(name):
    name = re.sub(r'[^\w\s-]', '', name)
    name = name.replace(" ", "_")
    return name[:120]


def parse_money(val):
    try:
        return float(val.replace("$", "").replace(",", ""))
    except:
        return 0


def is_real_person(name):
    name = name.lower()
    bad_words = [
        "llc", "l.l.c", "inc", "corp", "corporation",
        "company", "co.", "trust", "estate",
        "bank", "association", "holdings"
    ]
    return not any(word in name for word in bad_words)


def has_surplus_letter(docs):
    for d in docs:
        if "surplus letter" in d["name"].lower():
            return True
    return False


# -----------------------
# SESSION
# -----------------------

def warmup():
    print("🔄 Warming session...")
    
    session.get(BASE, headers=HEADERS)
    time.sleep(0.5)
    
    session.get(LIST_URL, headers=HEADERS)
    time.sleep(1)

    # ✅ REQUIRED (fix crash, no logic change)
    page = 1

    # 🔥 ONLY CHANGE: payload expanded
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",

        # added params
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterMinimumBidAmount": "",

        "filterParties": "",
        "filterAddress": "",
        "filterState": "",
        "filterZipCode": "",
        "filterOpeningBid": ""
    }

    session.post(LIST_URL, headers=HEADERS, data=payload)

    print("✅ Cookies:", session.cookies.get_dict())


def get_cases(page):
    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "50",
        "filterFiltered": "1",
        "isPublic": "1",

        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterBalanceType": "surplusWithoutPendingClaim",

        "filterSaleDateStart": "01/13/2026",
        "filterSaleDateStop": "01/13/2026",

        # added params
        "filterPartyName": "",
        "filterCaseNumber": "",
        "filterParcelNumber": "",
        "filterAppNumber": "",
        "filterCertNumber": "",
        "filterPropAddress": "",
        "filterMinimumBidAmount": "",

        "filterParties": "",
        "filterAddress": "",
        "filterState": "",
        "filterZipCode": "",
        "filterOpeningBid": ""
    }

    res = session.post(LIST_URL, headers=HEADERS, data=payload)

    print("STATUS:", res.status_code)

    if res.status_code != 200:
        print("❌ Failed page", page)
        return []

    return res.json().get("data", [])


def get_documents(case_id):
    payload = {"caseId": case_id}
    res = session.post(DOC_URL, headers=HEADERS, data=payload)

    if res.status_code != 200:
        return []

    return res.json().get("data", [])


def run():
    print("🚀 STARTING CLEAN PIPELINE")

    warmup()

    results = []
    page = 1

    while True:
        print(f"\n--- Page {page} ---")

        cases = get_cases(page)
        if not cases:
            break

        for c in cases:
            case_number = c["caseNumber"]
            case_id = c["caseId"]
            amount = parse_money(c.get("surplusAmount", "0"))

            if amount < 25000:
                continue

            print(f"🔎 {case_number} | ${amount}")

            docs = get_documents(case_id)

            if not has_surplus_letter(docs):
                continue

            results.append({
                "caseNumber": case_number,
                "caseId": case_id,
                "amount": amount
            })

            print(f"✅ SAVED CLEAN CASE: {case_number}")

        page += 1

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "caseNumber", "caseId", "amount"
        ])
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ DONE — {len(results)} clean cases saved")
    print(f"📄 CSV: {CSV_PATH}")


if __name__ == "__main__":
    run()