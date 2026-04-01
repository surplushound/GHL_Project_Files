import requests
import time

BASE = "https://lee.realtdm.com"
LIST_URL = f"{BASE}/public/cases/list"
DOC_LINK_URL = f"{BASE}/public/cases/getDocumentLink"


def fetch_document_link():
    session = requests.Session()

    print("🔌 Starting session...")

    # 🔥 STEP 1 — WARM-UP (CRITICAL)
    session.get(BASE)
    time.sleep(1)

    session.get(LIST_URL)
    time.sleep(1)

    # 🔥 STEP 2 — HEADERS
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "X-Requested-With": "XMLHttpRequest",
        "Origin": BASE,
        "Referer": LIST_URL
    }

    # 🔥 STEP 3 — PAYLOAD
    payload = {
        "documentID": "10338763",
        "caseLogID": "10338763",
        "type": "CASE_LOG",
        "isPublic": "1"
    }

    print("📡 Requesting document link...")

    response = session.post(DOC_LINK_URL, headers=headers, data=payload)

    print("STATUS:", response.status_code)
    print("CONTENT-TYPE:", response.headers.get("content-type"))
    print("RESPONSE PREVIEW:\n", response.text[:300])

    # 🔥 STEP 4 — PARSE + DOWNLOAD
    try:
        data = response.json()

        print("\n✅ JSON RESPONSE:")
        print(data)

        link = data.get("DATA", {}).get("DOCUMENTLINK")

        if link:
            print("\n📄 PDF LINK FOUND:")
            print(link)

            pdf_res = session.get(link)

            filename = "SURPLUS_LETTER.pdf"

            with open(filename, "wb") as f:
                f.write(pdf_res.content)

            print("✅ PDF SAVED:", filename)
        else:
            print("❌ No document link found")

        return data

    except Exception as e:
        print("\n⚠️ Not JSON (likely HTML)")
        print("ERROR:", e)
        print(response.text[:300])
        return response.text


if __name__ == "__main__":
    fetch_document_link()