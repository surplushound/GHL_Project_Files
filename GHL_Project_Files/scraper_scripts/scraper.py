import requests
import re
import csv
from datetime import datetime, timedelta

BASE_URL = "https://lee.realtdm.com/public"

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Content-Type": "application/json",
    "Origin": "https://lee.realtdm.com",
    "Referer": "https://lee.realtdm.com/public/cases",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


def is_real_person(name):
    if not name:
        return False

    name = name.upper()

    blacklist = [
        "LLC", "INC", "CORP", "CORPORATION",
        "TRUST", "BANK", "NA", "ASSOCIATION",
        "HOLDINGS", "COMPANY"
    ]

    if any(word in name for word in blacklist):
        return False

    return bool(re.match(r"^[A-Z ,.'-]{5,}$", name))


def get_all_cases(date_str):
    all_cases = []
    page = 1

    while True:
        payload = {
            "filterCaseStatus": 144,
            "saleDate": date_str,
            "page": page
        }

        res = requests.post(
            f"{BASE_URL}/cases/list",
            json=payload,
            headers=HEADERS
        )

        print(f"Page {page} status: {res.status_code}")
        print(res.text[:200])

        if res.status_code != 200:
            print("❌ Request blocked or failed")
            break

        data = res.json()

        cases = data.get("data", [])

        if not cases:
            break

        all_cases.extend(cases)
        print(f"Pulled page {page}, total cases: {len(all_cases)}")

        page += 1

    return all_cases


def extract_deals(cases, date_str):
    extracted = []

    for c in cases:
        case_number = c.get("caseNumber")

        sale_amount = c.get("saleAmount") or c.get("maxBid") or 0
        judgment = c.get("finalJudgmentAmount") or 0

        surplus = sale_amount - judgment if sale_amount and judgment else 0

        # 💰 Only keep strong deals
        if surplus < 25000:
            continue

        case_data = {
            "caseNumber": case_number,
            "saleDate": date_str,
            "address": c.get("propertyAddress"),
            "saleAmount": sale_amount,
            "judgment": judgment,
            "surplus": surplus,
            "owners": []
        }

        try:
            party_res = requests.post(
                f"{BASE_URL}/cases/dspCaseParties",
                json={"caseNumber": case_number},
                headers=HEADERS
            )

            if party_res.status_code != 200:
                print(f"Party fetch failed: {case_number}")
                continue

            party_data = party_res.json()
            parties = party_data.get("data", [])

            for p in parties:
                if p.get("partyType") == "DEFENDANT":
                    name = p.get("partyName")

                    if is_real_person(name):
                        case_data["owners"].append(name)

        except Exception as e:
            print(f"Party error {case_number}: {e}")

        if case_data["owners"]:
            extracted.append(case_data)

    return extracted


def save_to_csv(deals):
    keys = [
        "caseNumber",
        "saleDate",
        "address",
        "saleAmount",
        "judgment",
        "surplus",
        "owners"
    ]

    with open("lee_surplus_leads.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()

        for d in deals:
            d["owners"] = ", ".join(d["owners"])
            writer.writerow(d)

    print("✅ CSV EXPORTED: lee_surplus_leads.csv")


# 🚀 MAIN
if __name__ == "__main__":
    print("SCRIPT STARTED")

    date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    print(f"Running for date: {date}")

    cases = get_all_cases(date)
    print(f"Total cases pulled: {len(cases)}")

    deals = extract_deals(cases, date)
    print(f"Deals found: {len(deals)}")

    save_to_csv(deals)
