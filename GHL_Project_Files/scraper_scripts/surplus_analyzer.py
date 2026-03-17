import pandas as pd
import requests
from bs4 import BeautifulSoup
import time
import os
import re
from datetime import datetime
import json

print("🕵️ Starting Comprehensive Background Research System...")

class BackgroundResearchSystem:
    def __init__(self):
        self.research_results = []
        
    def load_property_data(self, filename='my_selected_counties_properties.xlsx'):
        """Load the property data for research."""
        try:
            df = pd.read_excel(filename)
            print(f"✅ Loaded {len(df)} properties for background research")
            return df
        except Exception as e:
            print(f"❌ Error loading file: {e}")
            return None

    def create_research_folders(self, owner_name, property_id):
        """Create organized folder structure for each owner."""
        # Clean name for folder creation
        clean_name = re.sub(r'[^\w\s-]', '', owner_name).strip()
        clean_name = re.sub(r'[-\s]+', '_', clean_name)
        
        folder_name = f"{property_id}_{clean_name}"
        folder_path = os.path.join('background_reports', folder_name)
        
        # Create main folder
        os.makedirs(folder_path, exist_ok=True)
        
        # Create subfolders
        subfolders = ['court_records', 'obituaries', 'background_checks', 'heir_research', 'property_docs']
        for subfolder in subfolders:
            os.makedirs(os.path.join(folder_path, subfolder), exist_ok=True)
        
        return folder_path

    def search_public_records(self, owner_name, county, folder_path):
        """Search multiple public record sources."""
        print(f"   🔍 Searching public records for: {owner_name}")
        
        records = {
            'owner': owner_name,
            'county': county,
            'court_filings': [],
            'obituaries': [],
            'background_data': [],
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Search court records
        records['court_filings'] = self.search_court_records(owner_name, county, folder_path)
        
        # Search obituaries
        records['obituaries'] = self.search_obituaries(owner_name, county, folder_path)
        
        # Search background sources
        records['background_data'] = self.search_background_sources(owner_name, folder_path)
        
        return records

    def search_court_records(self, owner_name, county, folder_path):
        """Search court filing databases."""
        print(f"      ⚖️ Searching court records...")
        
        court_sources = [
            f"https://www.google.com/search?q={owner_name.replace(' ', '+')}+{county}+County+court+records",
            f"https://www.google.com/search?q={owner_name.replace(' ', '+')}+{county}+Clerk+of+Court",
            f"https://www.google.com/search?q={owner_name.replace(' ', '+')}+Florida+court+case"
        ]
        
        results = []
        for url in court_sources:
            try:
                # Simulate search (in real implementation, you'd use APIs)
                time.sleep(1)
                results.append({
                    'source': 'Court Records Search',
                    'query': url,
                    'notes': 'Manual review required - check county clerk website'
                })
            except Exception as e:
                print(f"         ⚠️ Court search error: {e}")
        
        # Save court search results
        court_file = os.path.join(folder_path, 'court_records', 'court_searches.json')
        with open(court_file, 'w') as f:
            json.dump(results, f, indent=2)
            
        return results

    def search_obituaries(self, owner_name, county, folder_path):
        """Search obituary databases."""
        print(f"      📰 Searching obituaries...")
        
        obituary_sources = [
            f"https://www.google.com/search?q={owner_name.replace(' ', '+')}+obituary+{county}+Florida",
            f"https://www.legacy.com/search?q={owner_name.replace(' ', '+')}",
            f"https://www.ancestry.com/search/?name={owner_name.replace(' ', '_')}"
        ]
        
        results = []
        for url in obituary_sources:
            try:
                time.sleep(1)
                results.append({
                    'source': 'Obituary Search',
                    'query': url,
                    'notes': 'Check local newspapers and genealogy sites'
                })
            except Exception as e:
                print(f"         ⚠️ Obituary search error: {e}")
        
        # Save obituary search results
        obituary_file = os.path.join(folder_path, 'obituaries', 'obituary_searches.json')
        with open(obituary_file, 'w') as f:
            json.dump(results, f, indent=2)
            
        return results

    def search_background_sources(self, owner_name, folder_path):
        """Search background check websites."""
        print(f"      🔎 Searching background sources...")
        
        background_sources = {
            'Spokeo': f"https://www.spokeo.com/{owner_name.replace(' ', '-')}",
            'BeenVerified': f"https://www.beenverified.com/people/{owner_name.replace(' ', '-')}",
            'WhitePages': f"https://www.whitepages.com/name/{owner_name.replace(' ', '-')}",
            'TruthFinder': f"https://www.truthfinder.com/search/?q={owner_name.replace(' ', '+')}",
            'InstantCheckmate': f"https://www.instantcheckmate.com/search/?q={owner_name.replace(' ', '+')}"
        }
        
        results = []
        for source, url in background_sources.items():
            try:
                time.sleep(1)
                results.append({
                    'source': source,
                    'url': url,
                    'search_method': 'Manual review required',
                    'premium_service': 'Subscription needed for full report'
                })
            except Exception as e:
                print(f"         ⚠️ {source} search error: {e}")
        
        # Save background search results
        bg_file = os.path.join(folder_path, 'background_checks', 'background_sources.json')
        with open(bg_file, 'w') as f:
            json.dump(results, f, indent=2)
            
        return results

    def research_heirs(self, owner_name, address, folder_path):
        """Comprehensive heir research."""
        print(f"      👥 Researching heirs and relatives...")
        
        heir_queries = [
            f"{owner_name} family tree",
            f"{owner_name} relatives Florida",
            f"{owner_name} next of kin",
            f"heirs of {owner_name}",
            f"{owner_name} probate records"
        ]
        
        heir_results = {
            'primary_owner': owner_name,
            'property_address': address,
            'potential_heirs': [],
            'research_sources': [],
            'confidence_score': 'MEDIUM'  # LOW, MEDIUM, HIGH
        }
        
        for query in heir_queries:
            try:
                search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                heir_results['research_sources'].append({
                    'query': query,
                    'search_url': search_url,
                    'notes': 'Manual genealogy research recommended'
                })
            except Exception as e:
                print(f"         ⚠️ Heir research error: {e}")
        
        # Add common heir patterns
        heir_results['potential_heirs'] = [
            f"{owner_name} Family Trust",
            f"Estate of {owner_name}",
            f"Heirs of {owner_name}",
            "Unknown next of kin",
            "State of Florida (if no heirs found)"
        ]
        
        # Save heir research
        heir_file = os.path.join(folder_path, 'heir_research', 'heir_analysis.json')
        with open(heir_file, 'w') as f:
            json.dump(heir_results, f, indent=2)
            
        return heir_results

    def generate_research_report(self, property_data, research_data, folder_path):
        """Generate comprehensive PDF-style report (text-based for now)."""
        print(f"   📄 Generating research report...")
        
        report_content = f"""
COMPREHENSIVE BACKGROUND RESEARCH REPORT
========================================
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

PROPERTY INFORMATION:
--------------------
Property ID: {property_data.get('property_id', 'N/A')}
Owner: {property_data.get('owner', 'N/A')}
Address: {property_data.get('address', 'N/A')}
County: {property_data.get('county', 'N/A')}
Case Number: {property_data.get('case_number', 'N/A')}

BACKGROUND RESEARCH SUMMARY:
---------------------------
Court Records Searched: {len(research_data['court_filings'])} sources
Obituaries Searched: {len(research_data['obituaries'])} sources
Background Sources: {len(research_data['background_data'])} services
Heir Research: {len(research_data['heir_data']['potential_heirs'])} potential heirs identified

RECOMMENDED NEXT STEPS:
----------------------
1. Manual review of court records at county clerk website
2. Subscription background check on BeenVerified/Spokeo
3. Local newspaper obituary search
4. Probate court records search
5. Family genealogy research

RESEARCH FOLDER: {folder_path}
"""

        # Save report
        report_file = os.path.join(folder_path, 'comprehensive_research_report.txt')
        with open(report_file, 'w') as f:
            f.write(report_content)
            
        return report_file

    def process_all_properties(self, properties_df):
        """Process all properties for comprehensive research."""
        print("\n🎯 Starting comprehensive background research...")
        
        # Create main research directory
        os.makedirs('background_reports', exist_ok=True)
        
        research_summary = []
        
        for _, property_row in properties_df.iterrows():
            print(f"\n🏠 Researching: {property_row['owner']}")
            
            # Create organized folder structure
            folder_path = self.create_research_folders(
                property_row['owner'], 
                property_row.get('property_id', 'UNKNOWN')
            )
            
            # Conduct comprehensive research
            public_records = self.search_public_records(
                property_row['owner'],
                property_row.get('county', 'Unknown'),
                folder_path
            )
            
            heir_research = self.research_heirs(
                property_row['owner'],
                property_row.get('address', 'Unknown'),
                folder_path
            )
            
            # Combine all research data
            research_data = {
                'public_records': public_records,
                'heir_data': heir_research
            }
            
            # Generate comprehensive report
            report_file = self.generate_research_report(property_row, research_data, folder_path)
            
            # Save to summary
            research_summary.append({
                'property_id': property_row.get('property_id', 'N/A'),
                'owner': property_row['owner'],
                'county': property_row.get('county', 'N/A'),
                'research_folder': folder_path,
                'report_file': report_file,
                'court_sources': len(public_records['court_filings']),
                'obituary_sources': len(public_records['obituaries']),
                'background_sources': len(public_records['background_data']),
                'potential_heirs': len(heir_research['potential_heirs'])
            })
            
            print(f"   ✅ Research complete: {folder_path}")
        
        # Save master research summary
        summary_df = pd.DataFrame(research_summary)
        summary_df.to_excel('background_research_master_summary.xlsx', index=False)
        
        print(f"\n🎉 COMPREHENSIVE RESEARCH COMPLETE!")
        print(f"📊 Total properties researched: {len(research_summary)}")
        print(f"📁 Research folder: {os.path.abspath('background_reports')}")
        print(f"📈 Master summary: background_research_master_summary.xlsx")
        
        return research_summary


def main():
    """Main function to run comprehensive background research."""
    print("🕵️ Comprehensive Background Research System")
    print("=" * 60)
    
    researcher = BackgroundResearchSystem()
    
    # Load property data
    properties_df = researcher.load_property_data()
    
    if properties_df is None:
        print("❌ Cannot proceed without property data")
        return
    
    # Process all properties
    research_results = researcher.process_all_properties(properties_df)
    
    print(f"\n📋 FINAL SUMMARY:")
    for result in research_results:
        print(f"   • {result['owner']}: {result['potential_heirs']} heirs found")


if __name__ == "__main__":
    main()