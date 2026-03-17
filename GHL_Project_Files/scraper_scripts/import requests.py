import requests
from bs4 import BeautifulSoup

url = "https://lee.realtdm.com/public/cases/list"

payload = {
    "filterPageNumber": "1",
    "filterCasesPerPage": "20",
    "filterFiltered": "1",
    "sectionRouteCode": "",
    "isPublic": "1",
    "filterCaseStatus": "144,733,734,150,152,151,146,145,148,444,443",
    "filterPartyName": "",
    "filterCaseNumber": "",
    "filterParcelNumber": "",
    "filterAppNumber": "",
    "filterCertNumber": "",
    "filterPropAddress": "",
    "filterSaleDateStop": "03/13/2026",
    "filterSaleDateStart": "01/13/2026",
    "filterBalanceType": "surplusWithoutPendingClaim"
}

headers = {
    "User-Agent": "Mozilla/5.0",
    "Content-Type": "application/x-www-form-urlencoded"
}

r = requests.post(url, data=payload, headers=headers)

print(r.status_code)

soup = BeautifulSoup(r.text, "lxml")

rows = soup.select("table tbody tr")

for row in rows:
    cols = [c.get_text(strip=True) for c in row.find_all("td")]
    print(cols)