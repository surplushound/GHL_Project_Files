import requests
import json
import os
import re

# LEE COUNTY REALTDM SCRAPER USING CRAWL4AI PARTERNS
# This script replicates the browser session from the HAR files

def scrape_lee_county(sale_date="02/24/2026"):
    url = "https://lee.realtdm.com/public/cases/list"
    
    # Headers extracted from HAR
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Content-Type": "application/x-www-form-urlencoded",
        "Origin": "https://lee.realtdm.com",
        "Referer": "https://lee.realtdm.com/public/cases/list",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
        "Upgrade-Insecure-Requests": "1"
    }

    # Cookies extracted from HAR (Note: These might expire, but we'll use them as starting point)
    # Ideally, we'd get these from a first GET request
    cookies = {
        # Placeholders - the n8n workflow should pass these or we handle session here
        # For now, we'll try to initiate a session if none provided
    }

    # POST Payload from HAR
    data = {
        "filterPageNumber": "1",
        "filterCasesPerPage": "50",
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
        "filterSaleDateStart": sale_date,
        "filterSaleDateStop": sale_date,
        "filterBalanceType": "surplusWithoutClaim"
    }

    print(f"Requesting cases for {sale_date}...")
    
    # We use a session to handle cookies automatically
    session = requests.Session()
    
    # Initial GET to establish cookies if needed
    session.get("https://lee.realtdm.com/public/cases/list", headers={"User-Agent": headers["User-Agent"]})
    
    response = session.post(url, headers=headers, data=data)
    
    if response.status_code != 200:
        print(f"Error: Received status code {response.status_code}")
        return []

    html_content = response.text
    print(f"Received {len(html_content)} bytes of HTML.")

    # Now we'd normally send this to Crawl4AI for extraction.
    # Since we're in a script, we can call the local Crawl4AI API if available, 
    # or just parse here if it's simpler for n8n.
    
    # For now, let's extract the cases using regex (similar to previous working scripts)
    # but structured for the Crawl4AI extraction pattern
    
    cases = []
    # Match rows: <td class="case-check text-center" data-caseid="(\d+)"> ... value="(\d+\|\d+)"
    row_pattern = re.compile(r'<td class="case-check[^"]*" data-caseid="(\d+)">.*?value="([^"]+)"', re.S)
    status_pattern = re.compile(r'<td class="text-left">([^<]+)</td>', re.S)
    
    matches = row_pattern.findall(html_content)
    status_matches = status_pattern.findall(html_content)
    
    for i, match in enumerate(matches):
        case_id_internal = match[0]
        combined_val = match[1] # e.g. "29262|2016001904"
        case_id = combined_val.split('|')[0]
        case_number = combined_val.split('|')[1] if '|' in combined_val else 'N/A'
        status = status_matches[i].strip() if i < len(status_matches) else 'N/A'
        
        # Skip header
        if status.lower() == "status":
            continue
            
        cases.append({
            "caseId": case_id,
            "caseNumber": case_number,
            "status": status,
            "internalId": case_id_internal
        })

    return cases

from datetime import datetime, timedelta

def scrape_range(start_date, end_date):

    start = datetime.strptime(start_date, "%m/%d/%Y")
    end = datetime.strptime(end_date, "%m/%d/%Y")

    all_cases = []

    current = start
    while current <= end:

        date_str = current.strftime("%m/%d/%Y")

        try:
            results = scrape_lee_county(date_str)
            print(f"{date_str} -> {len(results)} cases")

            for r in results:
                r["saleDate"] = date_str

            all_cases.extend(results)

        except Exception as e:
            print(f"Error on {date_str}: {e}")

        current += timedelta(days=1)

    return all_cases


if __name__ == "__main__":

    results = scrape_range("01/01/2026", "03/16/2026")

    with open("lee_cases_extracted.json", "w") as f:
        json.dump(results, f, indent=2)

    print(f"\nTotal cases collected: {len(results)}")