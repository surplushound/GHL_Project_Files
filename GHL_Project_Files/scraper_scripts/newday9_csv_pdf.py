import os
import json
import csv
import requests
import time
from PyPDF2 import PdfReader
from io import BytesIO

BASE = "https://lee.realtdm.com"
PDF_URL = f"{BASE}/public/cases/viewDocument"

BASE_DIR = "lee_county"
CASES_DIR = os.path.join(BASE_DIR, "cases")
PDF_DIR = os.path.join(BASE_DIR, "pdfs")
CSV_DIR = os.path.join(BASE_DIR, "csv")

os.makedirs(CSV_DIR, exist_ok=True)

session = requests.Session()

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "*/*",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest"
}

# ---------------- HELPERS ----------------

def is_real_person(name):
    bad = ["LLC","INC","CORP","COMPANY","CO.","BANK","TRUST","FBO","ESTATE","HOLDINGS","GROUP"]
    return not any(x in name.upper() for x in bad)


def parse_money(val):
    try:
        return float(val.replace("$","").replace(",",""))
    except:
        return 0


def pdf_has_claim(content):
    try:
        reader = PdfReader(BytesIO(content))
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        text = text.lower()

        keywords = ["claim", "assignment", "claimant", "filed by"]

        return any(k in text for k in keywords)

    except:
        return False


def download_pdf(case_number, doc_id, doc_name, pdf_path):
    res = session.post(
        PDF_URL,
        headers=HEADERS,
        data={
            "documentId": doc_id,
            "isPublic": "1"
        }
    )

    if res.status_code == 200 and "pdf" in res.headers.get("Content-Type", "").lower():
        folder = os.path.join(pdf_path, case_number)
        os.makedirs(folder, exist_ok=True)

        safe = doc_name.replace("/", "_").replace(" ", "_")[:50]
        path = os.path.join(folder, f"{safe}.pdf")

        with open(path, "wb") as f:
            f.write(res.content)

        return res.content

    return None


# ---------------- MAIN ----------------

def run():
    print("📄 Processing PDFs + filtering...")

    output_file = os.path.join(CSV_DIR, "final_filtered.csv")

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Case Number",
            "Owner Name",
            "Street",
            "City",
            "State",
            "Zip",
            "Surplus",
            "Sale Date"
        ])

        # loop all date folders
        for date_folder in os.listdir(CASES_DIR):
            case_path = os.path.join(CASES_DIR, date_folder)
            pdf_path = os.path.join(PDF_DIR, date_folder)

            if not os.path.isdir(case_path):
                continue

            for file in os.listdir(case_path):
                if not file.endswith(".json"):
                    continue

                with open(os.path.join(case_path, file), "r") as jf:
                    data = json.load(jf)

                surplus_val = parse_money(data["surplus"])
                if surplus_val < 25000:
                    continue

                case_number = data["case_number"]
                has_claim = False

                for doc in data.get("documents", []):
                    content = download_pdf(
                        case_number,
                        doc["id"],
                        doc["name"],
                        pdf_path
                    )

                    if content and pdf_has_claim(content):
                        print(f"❌ Claim found: {case_number}")
                        has_claim = True
                        break

                    time.sleep(0.4)

                if has_claim:
                    continue

                for p in data["parties"]:
                    if p["role"] != "OWNER":
                        continue

                    if not is_real_person(p["name"]):
                        continue

                    writer.writerow([
                        case_number,
                        p["name"],
                        p["street"],
                        p["city"],
                        p["state"],
                        p["zip"],
                        data["surplus"],
                        data["sale_date"]
                    ])

    print("✅ FINAL FILTERED CSV READY")


if __name__ == "__main__":
    run()