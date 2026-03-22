import requests
from bs4 import BeautifulSoup
import csv
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DETAILS_URL = f"{BASE}/public/cases/dspCaseParties"

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": BASE,
    "Referer": LIST_URL,
    "X-Requested-With": "XMLHttpRequest"
}


def get_cases():
    page = 1
    all_cases = []

    # establish session
    session.get(BASE, headers=HEADERS)
    session.get(LIST_URL, headers=HEADERS)

    while True:
        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "filterClear": "false",
            "isPublic": "1",
            "filterCaseStatus": "144",
            "filterBalanceType": "surplus_without_pending_claim"
        }

        res = session.post(LIST_URL, headers=HEADERS, data=payload)

        print(f"Page {page}: {res.status_code}")

        if res.status_code != 200:
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            break

        for r in rows:
            cols = r.find_all("td")

            if len(cols) < 8:
                continue

            try:
                surplus = float(cols[7].text.strip().replace("$", "").replace(",", ""))
            except:
                continue

            all_cases.append({
                "caseID": r.get("data-caseid"),
                "caseNumber": cols[2].text.strip(),
                "saleDate": cols[6].text.strip(),
                "surplus": surplus
            })

        page += 1
        time.sleep(1)

    return all_cases


def get_details(case_id):
    res = session.post(
        DETAILS_URL,
        headers=HEADERS,
        data={
            "caseID": case_id,
            "isPublic": "1"
        }
    )

    if res.status_code != 200:
        return [], ""

    soup = BeautifulSoup(res.text, "html.parser")

    owners = []
    address = ""
    seen = set()

    for row in soup.select("table.table-public tr"):
        cols = row.find_all("td")

        if len(cols) < 7:
            continue

        name = cols[0].get_text(strip=True)
        party_type = cols[1].get_text(strip=True)
        street = cols[2].get_text(strip=True)
        city = cols[3].get_text(strip=True)
        state = cols[4].get_text(strip=True)
        zip_code = cols[5].get_text(strip=True)

        if party_type == "OWNER":
            if name in seen:
                continue

            seen.add(name)

            full_address = f"{street}, {city}, {state} {zip_code}"

            owners.append(name)

            if not address:
                address = full_address

    return owners, address


def run():
    cases = get_cases()
    print(f"Total cases: {len(cases)}")

    results = []

    for c in cases:
        if c["surplus"] < 25000:
            continue

        owners, address = get_details(c["caseID"])

        if not owners:
            continue

        results.append({
            "caseNumber": c["caseNumber"],
            "saleDate": c["saleDate"],
            "surplus": c["surplus"],
            "address": address,
            "owners": ", ".join(owners)
        })

        time.sleep(0.5)

    with open("lee_FINAL.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["caseNumber", "saleDate", "surplus", "address", "owners"]
        )
        writer.writeheader()
        writer.writerows(results)

    print(f"Done: {len(results)} deals saved")


if __name__ == "__main__":
    run()