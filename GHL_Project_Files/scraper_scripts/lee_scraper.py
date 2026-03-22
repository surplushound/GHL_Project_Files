from playwright.sync_api import sync_playwright
import requests

BASE_URL = "https://lee.realtdm.com/public/cases/list"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("Opening site...")
        page.goto(BASE_URL)
        page.wait_for_timeout(6000)

        print("Getting cookies...")
        cookies = context.cookies()
        cookie_dict = {c['name']: c['value'] for c in cookies}

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Origin": "https://lee.realtdm.com",
            "Referer": BASE_URL,
            "Content-Type": "application/x-www-form-urlencoded"
        }

        print("Waiting for rows to load...")

        page.wait_for_function(
            "() => document.querySelectorAll('tr.load-case').length > 0"
        )

        page.wait_for_timeout(2000)

        rows = page.locator("tr.load-case")
        count = rows.count()

        print(f"Found {count} rows")
        
        for i in range(min(count, 5)):
            print(f"Processing row {i+1}")

            row = rows.nth(i)

            case_id = row.get_attribute("data-caseID")
            print(f"Case ID: {case_id}")

            response = requests.post(
                "https://lee.realtdm.com/public/cases/details",
                headers=headers,
                cookies=cookie_dict,
                data={
                    "caseID": case_id,
                    "isPublic": "1"
                }
            )

            print(f"Status: {response.status_code}")

            with open("debug.html", "w", encoding="utf-8") as f:
                f.write(response.text)

        browser.close()


if __name__ == "__main__":
    run()