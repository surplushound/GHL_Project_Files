from playwright.sync_api import sync_playwright
import requests

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    print("Opening site...")
    page.goto("https://lee.realtdm.com/public/cases/list")

    # wait for JS + session to fully load
    page.wait_for_timeout(6000)

    print("Getting cookies...")
    cookies = context.cookies()

    # convert cookies to dict
    cookie_dict = {c['name']: c['value'] for c in cookies}
    print("COOKIES:", cookie_dict)

    # 🔥 test request using real session
    url = "https://lee.realtdm.com/public/cases/details"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Origin": "https://lee.realtdm.com",
        "Referer": "https://lee.realtdm.com/public/cases/list",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {
        "caseID": "82761",
        "isPublic": "1"
    }

    print("Sending request...")
    response = requests.post(url, headers=headers, cookies=cookie_dict, data=data)

    print("STATUS:", response.status_code)
    print(response.text[:1000])

    browser.close()