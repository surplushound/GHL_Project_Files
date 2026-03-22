from bs4 import BeautifulSoup

# 👉 YOUR FILE PATH
file_path = r"D:\share\Automated_Scraping_Workflows\GHL_Project_Files\scraper_scripts\the_HTML_Full_lee_layout.html"

# Read the saved HTML
with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

rows = soup.select("tr.load-case")

results = []

for row in rows:
    cols = row.find_all("td")

    if len(cols) < 8:
        continue

    data = {
        "status": cols[1].text.strip(),
        "case_number": cols[2].text.strip(),
        "date_created": cols[3].text.strip(),
        "app_number": cols[4].text.strip(),
        "parcel": cols[5].text.strip(),
        "sale_date": cols[6].text.strip(),
        "surplus": cols[7].text.strip()
    }

    results.append(data)

# Print results
for r in results:
    print(r)

print(f"\nTotal cases found: {len(results)}")