import os
import json
import csv

RAW_DIR = "output_lee/raw_cases"
OUTPUT_CSV = "output_lee/final_output.csv"

# ---------------- FILTERS ----------------

def is_real_person(name):
    name = name.upper()

    bad = [
        "LLC","INC","CORP","COMPANY","CO.",
        "BANK","TRUST","FBO","ESTATE",
        "HOLDINGS","GROUP","ASSOCIATES"
    ]

    return not any(x in name for x in bad)


def parse_money(val):
    try:
        return float(val.replace("$","").replace(",",""))
    except:
        return 0


# ---------------- MAIN ----------------

def run():
    print("📊 Parsing JSON → CSV...")

    files = os.listdir(RAW_DIR)

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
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

        for file in files:
            if not file.endswith(".json"):
                continue

            path = os.path.join(RAW_DIR, file)

            with open(path, "r") as jf:
                data = json.load(jf)

            surplus_val = parse_money(data["surplus"])

            # 🔥 FILTER: 25K+
            if surplus_val < 25000:
                continue

            sale_date = data["sale_date"]

            for p in data["parties"]:
                if p["role"] != "OWNER":
                    continue

                if not is_real_person(p["name"]):
                    continue

                writer.writerow([
                    data["case_number"],
                    p["name"],
                    p["street"],
                    p["city"],
                    p["state"],
                    p["zip"],
                    data["surplus"],
                    sale_date
                ])

    print("✅ CSV COMPLETE")


if __name__ == "__main__":
    run()