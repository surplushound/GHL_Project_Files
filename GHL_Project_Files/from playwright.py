from playwright.sync_api import sync_playwright
import re

BASE_URL = "https://lee.realtdm.com/public/cases/list"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("Opening site (for session)...")
        page.goto(BASE_URL)
        page.wait_for_timeout(6000)

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Origin": "https://lee.realtdm.com",
            "Referer": BASE_URL,
            "Content-Type": "application/x-www-form-urlencoded"
        }

        payload = {
            "filterPageNumber": "1",
            "filterCasesPerPage": "100",
            "filterFiltered": "1",
            "isPublic": "1",
            "filterCaseStatus": "144",
            "filterBalanceType": "surplusWithoutPendingClaim"
        }

        print("Requesting case list...")

        response = context.request.post(
            BASE_URL,
            headers=headers,
            form=payload
        )

        print("Status:", response.status)

        html = response.text()

        with open("list.html", "w", encoding="utf-8") as f:
            f.write(html)

        print("Saved list.html")

        case_ids = re.findall(r'data-caseID="(\d+)"', html)

        print(f"Found {len(case_ids)} case IDs")

        for case_id in case_ids[:5]:
            print(f"Fetching case {case_id}")

            detail_response = context.request.post(
                "https://lee.realtdm.com/public/cases/details",
                headers=headers,
                form={
                    "caseID": case_id,
                    "isPublic": "1"
                }
            )

            print("Detail status:", detail_response.status)

            with open(f"case_{case_id}.html", "w", encoding="utf-8") as f:
                f.write(detail_response.text())

            print(f"Saved case {case_id}")

        print("Done.")
        browser.close()


if __name__ == "__main__":
    run()