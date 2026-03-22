import requests
from bs4 import BeautifulSoup
import csv

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"

session = requests.Session()

# ✅ establish session properly
session.get(BASE)
session.get(f"{BASE}/public/cases/search")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Content-Type": "application/x-www-form-urlencoded",
    "Origin": BASE,
    "Referer": f"{BASE}/public/cases/search",
    "Connection": "keep-alive"
}


def get_cases():
    results = []
    page = 1

    while True:
        payload = {
            "filterPageNumber": str(page),
            "filterCasesPerPage": "20",
            "filterFiltered": "1",
            "sectionRouteCode": "",
            "isPublic": "1",

            # 🔑 EXACT VALUES FROM HTML
            "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
            "filterBalanceType": "surplusWithoutPendingClaim",

            "filterSaleDateStart": "",
            "filterSaleDateStop": ""
        }

        res = session.post(LIST_URL, data=payload, headers=HEADERS)

        print(f"Page {page} status: {res.status_code}")

        if res.status_code != 200:
            print(res.text[:300])
            break

        soup = BeautifulSoup(res.text, "html.parser")
        rows = soup.select("tr.load-case")

        if not rows:
            break

        for r in rows:
            cols = r.find_all("td")
            if len(cols) < 8:
                continue

            case_id = r.get("data-caseid")
            case_number = cols[2].text.strip()
            sale_date = cols[6].text.strip()

            surplus = float(
                cols[7].text.strip().replace("$", "").replace(",", "")
            )

            results.append({
                "caseID": case_id,
                "caseNumber": case_number,
                "saleDate": sale_date,
                "surplus": surplus
            })

        print(f"Page {page} scraped ({len(rows)} rows)")
        page += 1

    return results


def get_details(case_id):
    res = session.post(
        f"{BASE}/public/cases/details",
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

    for row in soup.select("tr"):
        text = row.get_text(" ", strip=True).upper()
        if "DEFENDANT" in text:
            owners.append(row.get_text(" ", strip=True))

    for td in soup.select("td"):
        t = td.get_text(strip=True)
        if any(x in t for x in ["ST", "DR", "RD", "AVE", "LN"]):
            address = t
            break

    return owners, address


def run():
    cases = get_cases()
    print(f"Total cases: {len(cases)}")

    final = []

    for c in cases:
        if c["surplus"] < 25000:
            continue

        print(f"Processing {c['caseNumber']} | ${c['surplus']}")

        owners, address = get_details(c["caseID"])

        if not owners:
            continue

        final.append({
            "caseNumber": c["caseNumber"],
            "saleDate": c["saleDate"],
            "surplus": c["surplus"],
            "address": address,
            "owners": ", ".join(owners)
        })

    with open("lee_direct_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["caseNumber", "saleDate", "surplus", "address", "owners"]
        )
        writer.writeheader()
        writer.writerows(final)

    print(f"\n✅ DONE — {len(final)} deals saved to lee_direct_results.csv")


if __name__ == "__main__":
    run()