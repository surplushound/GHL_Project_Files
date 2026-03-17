import json
import re
import os

file_path = r'c:\Users\fifty\OneDrive\GHL Project Files\lee_full_12-02-2025.json'
output_path = r'c:\Users\fifty\OneDrive\GHL Project Files\lee_parsed_12-02-2025.json'

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()
    if content.startswith('Yeah.'):
        content = content[5:]
    data = json.loads(content)

results = []
for entry in data:
    if entry.get('sale_date') == '12/02/2025':
        case_num = entry.get('case_number', 'N/A')
        surplus = entry.get('surplus', 'N/A')
        parcel = entry.get('parcel', 'N/A')
        
        parties_body = entry.get('details', {}).get('parties', {}).get('body', '')
        owner = 'N/A'
        owner_addr = 'N/A'
        
        # Look for the row containing OWNER
        row_match = re.search(r'<tr>\s*<td>\s*(.*?)\s*</td>\s*<td class="text-small">OWNER</td>\s*<td class="text-small">([^<]*)</td>\s*<td class="text-small">([^<]*)</td>\s*<td class="text-small">([^<]*)</td>\s*<td class="text-small">([^<]*)</td>', parties_body, re.S)
        if row_match:
            owner = re.sub(r'<[^>]*>', '', row_match.group(1)).strip()
            street = row_match.group(2).strip()
            city = row_match.group(3).strip()
            state = row_match.group(4).strip()
            zip_code = row_match.group(5).strip()
            owner_addr = f'{street}, {city}, {state} {zip_code}'
            
        results.append({
            'Case Number': case_num,
            'Owner': owner,
            'Owner Address': owner_addr,
            'Parcel': parcel,
            'Surplus': surplus
        })

with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2)

print(f'Successfully parsed {len(results)} cases to {output_path}')
# Also print a markdown table for the user
print('\n| Case Number | Owner | Owner Address | Parcel | Surplus |')
print('| --- | --- | --- | --- | --- |')
for r in results:
    print(f"| {r['Case Number']} | {r['Owner']} | {r['Owner Address']} | {r['Parcel']} | {r['Surplus']} |")
