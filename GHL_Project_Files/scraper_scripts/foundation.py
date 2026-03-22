import requests

session = requests.Session()

# 🔑 Set headers ONCE
session.headers.update({
    "User-Agent": "Mozilla/5.0",
    "Origin": "https://lee.realtdm.com",
    "Referer": "https://lee.realtdm.com/public/cases/list",
    "Content-Type": "application/x-www-form-urlencoded"
})

# 🔑 Set cookies (from DevTools)
session.cookies.update({
    "cfid": "b0494324-99d4-4525-ad8d-02583b977361",
    "cftoken": "0",
    "JSESSIONID": "FFF277DF98A11B07770FDFC6EEADF7D6",
    "AWSALB": "/APqVuOWn/T60OwgxxIknOZNsjUSZXsDcCzElonH2J/C8X284lFoavZQ87UnsxfoJlzvhj91QexhB/Lvwv8lEfnp/kcsXzKIXO3u3Tnzf6MdWalH2pss8vKQy0M5",
    "AWSALBCORS": "/APqVuOWn/T60OwgxxIknOZNsjUSZXsDcCzElonH2J/C8X284lFoavZQ87UnsxfoJlzvhj91QexhB/Lvwv8lEfnp/kcsXzKIXO3u3Tnzf6MdWalH2pss8vKQy0M5"
})

# 🔥 TEST CASE
case_id = "82761"

url = "https://lee.realtdm.com/public/cases/details"

data = {
    "caseID": case_id,
    "isPublic": "1"
}

response = session.post(url, data=data)

print("STATUS:", response.status_code)
print(response.text[:2000])