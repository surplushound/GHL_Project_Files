import json
import os

files = [
    "lee.realtdm_list_public_Post_Cookies.har",
    "lee.realtdm_list_public_Post_Headers.har",
    "lee.realtdm_list_public_Post_Iniciator.har",
    "lee.realtdm_list_public_Post_Payload.har",
    "lee.realtdm_list_public_Post_Response.har"
]

base_path = r"D:\share\Desktop\Opportunity and contacts  Donna API's_files"

all_data = {}

for filename in files:
    full_path = os.path.join(base_path, filename)
    if not os.path.exists(full_path):
        print(f"Skipping {filename}: Not found")
        continue
        
    print(f"\n{'='*20} {filename} {'='*20}")
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        for entry in data['log']['entries']:
            request = entry['request']
            if 'public/cases/list' in request['url']:
                print(f"URL: {request['url']}")
                print(f"Method: {request['method']}")
                
                print("\n--- Headers ---")
                for h in request['headers']:
                    print(f"{h['name']}: {h['value']}")
                
                if 'postData' in request:
                    print("\n--- Post Data ---")
                    pd = request['postData']
                    if 'params' in pd:
                        for p in pd['params']:
                            print(f"{p['name']}: {p['value']}")
                    elif 'text' in pd:
                        print(pd['text'])
                
                # Check response structure in the Response file
                if filename == "lee.realtdm_list_public_Post_Response.har":
                    response = entry['response']
                    print("\n--- Response Status ---")
                    print(f"Status: {response['status']} {response['statusText']}")
                    if 'content' in response and 'text' in response['content']:
                        print("\n--- Response Content (Snippet) ---")
                        print(response['content']['text'][:500])
                
                break
    except Exception as e:
        print(f"Error reading {filename}: {e}")
