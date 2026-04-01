import requests
from bs4 import BeautifulSoup

url = "https://lee.realtdm.com/public/cases/list"

session = requests.Session()
session.get("https://lee.realtdm.com")  # start session

all_results = []

for page in range(1, 6):  # adjust range later
    print(f"Scraping page {page}...")

    payload = {
        "filterPageNumber": str(page),
        "filterCasesPerPage": "20",
        "filterFiltered": "1",
        "sectionRouteCode": "",
        "isPublic": "1",
        "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
        "filterSaleDateStart": "02/10/2026",
        "filterSaleDateStop": "02/10/2026",
        "filterBalanceType": "surplusWithoutPendingClaim"
    }

    res = session.post(url, data=payload)
    soup = BeautifulSoup(res.text, "html.parser")

    rows = soup.select("tr.load-case")

    if not rows:
        break  # stop if no more pages

    for row in rows:
        cols = row.find_all("td")

        if len(cols) < 8:
            continue

        surplus_text = cols[7].text.strip().replace("$", "").replace(",", "")
        surplus_value = float(surplus_text)

        # ✅ FILTER ≥ 25K
        if surplus_value < 25000:
            continue

        all_results.append({
            "case_number": cols[2].text.strip(),
            "parcel": cols[5].text.strip(),
            "sale_date": cols[6].text.strip(),
            "surplus": surplus_value
        })

print("\n=== RESULTS ≥ $25K ===")
for r in all_results:
    print(r)

print(f"\nTotal high-value cases: {len(all_results)}")