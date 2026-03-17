import json
import os

base = r"D:\share\Desktop\Opportunity and contacts  Donna API's_files"
fpath = os.path.join(base, "lee.realtdm_list_public_Post_Cookies.har")

try:
    with open(fpath, 'r', encoding='utf-8') as f:
        d = json.load(f)
    
    entries = d['log']['entries']
    target_entries = [e for e in entries if 'public/cases/list' in e['request']['url']]
    
    if target_entries:
        cookies = [h['value'] for h in target_entries[0]['request']['headers'] if h['name'].lower() == 'cookie']
        if cookies:
            print(cookies[0])
        else:
            print("No Cookie Found")
    else:
        print("No Target URL Found in HAR")
except Exception as e:
    print(f"Error: {e}")
