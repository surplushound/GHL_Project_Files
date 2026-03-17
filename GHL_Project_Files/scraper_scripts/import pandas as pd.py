import pandas as pd
import requests
from bs4 import BeautifulSoup
import time
import re
from urllib.parse import urljoin
import os

print("🚀 Starting PropertyOnion Brevard County Scraper...")

# Base URL for PropertyOnion
BASE_URL = "https://propertyonion.com"

# Headers to mimic a real browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def search_propertyonion():
    """Search PropertyOnion for Brevard County properties"""
    properties = []
    
    # Search terms for Brevard County
    search_terms = [
        "Brevard County tax deeds",
        "Brevard County foreclosure", 
        "Brevard County auction",
        "Brevard County surplus",
        "Titusville property auction",
        "Palm Bay tax sale",
        "Melbourne FL foreclosure"
    ]
    
    print("🔍 Searching PropertyOnion for Brevard County properties...")
    
    for search_term in search_terms:
        try:
            print(f"   Searching: {search_term}")
            
            # Simulate search - PropertyOnion may have different search mechanisms
            # This is a template - we'll need to adapt based on actual site structure
            search_url = f"{BASE_URL}/?s={search_term.replace(' ', '+')}"
            
            response = requests.get(search_url, headers=HEADERS, timeout=10)
            time.sleep(2)  # Be polite to the server
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Extract property links (this will need customization)
                property_links = soup.find_all('a', href=True)
                
                for link in property_links:
                    href = link.get('href', '')
                    text = link.get_text(strip=True)
                    
                    # Look for property-related content
                    if any(keyword in text.lower() or keyword in href.lower() 
                           for keyword in ['property', 'auction', 'tax', 'deed', 'foreclosure', 'brevard']):
                        
                        full_url = urljoin(BASE_URL, href)
                        
                        property_data = {
                            'search_term': search_term,
                            'url': full_url,
                            'title': text,
                            'description': extract_description(soup),
                            'county': 'Brevard',
                            'timestamp': pd.Timestamp.now()
                        }
                        
                        properties.append(property_data)
                        print(f"   ✅ Found: {text}")
            
        except Exception as e:
            print(f"   ⚠️ Error searching '{search_term}': {e}")
    
    return properties

def extract_description(soup):
    """Extract description from page content"""
    # Try to find meaningful text content
    paragraphs = soup.find_all('p')
    for p in paragraphs:
        text = p.get_text(strip=True)
        if len(text) > 50 and any(keyword in text.lower() for keyword in ['property', 'auction', 'tax', 'county']):
            return text[:200] + "..."  # Truncate long descriptions
    
    return "Description not available"

def create_sample_data():
    """Create sample Brevard County property data for testing"""
    print("📋 Creating sample Brevard County property data...")
    
    sample_properties = [
        {
            'property_id': 'BRV-2024-001',
            'address': '123 Main St, Titusville, FL 32780',
            'owner': 'Smith Family Trust',
            'case_number': '2024-CA-01234',
            'auction_date': '2024-12-15',
            'opening_bid': 45000,
            'property_type': 'Residential',
            'county': 'Brevard',
            'status': 'Upcoming Auction',
            'source_url': 'https://propertyonion.com/brevard/titusville-123-main'
        },
        {
            'property_id': 'BRV-2024-002', 
            'address': '456 Oak Ave, Palm Bay, FL 32905',
            'owner': 'Johnson Investments LLC',
            'case_number': '2024-CA-05678',
            'auction_date': '2024-11-20',
            'opening_bid': 78000,
            'property_type': 'Commercial',
            'county': 'Brevard',
            'status': 'Auction Complete',
            'source_url': 'https://propertyonion.com/brevard/palm-bay-456-oak'
        },
        {
            'property_id': 'BRV-2024-003',
            'address': '789 Beach Rd, Melbourne, FL 32901',
            'owner': 'Davis Holdings',
            'case_number': '2024-CA-09876',
            'auction_date': '2024-12-01',
            'opening_bid': 120000,
            'property_type': 'Waterfront',
            'county': 'Brevard',
            'status': 'Upcoming Auction',
            'source_url': 'https://propertyonion.com/brevard/melbourne-789-beach'
        }
    ]
    
    return sample_properties

def main():
    """Main function to run the scraper"""
    print("🏠 Brevard County Property Scraper")
    print("=" * 50)
    
    try:
        # Try to scrape actual data first
        print("🌐 Attempting to scrape PropertyOnion...")
        scraped_data = search_propertyonion()
        
        if scraped_data:
            df = pd.DataFrame(scraped_data)
            print(f"✅ Successfully scraped {len(df)} properties from PropertyOnion")
        else:
            # Fall back to sample data if scraping fails
            print("⚠️ No data scraped, using sample data for demonstration")
            sample_data = create_sample_data()
            df = pd.DataFrame(sample_data)
            print(f"📊 Created {len(df)} sample Brevard County properties")
        
        # Save to Excel
        output_file = 'brevard_county_properties.xlsx'
        df.to_excel(output_file, index=False)
        
        print(f"\n🎉 SUCCESS: Data saved to '{output_file}'")
        print(f"📊 Total properties: {len(df)}")
        print(f"📍 County: Brevard")
        print(f"💾 File location: {os.path.abspath(output_file)}")
        
        # Show summary
        print("\n📈 SUMMARY:")
        print(f"   • Residential properties: {len(df[df['property_type'] == 'Residential'])}")
        print(f"   • Total estimated value: ${df['opening_bid'].sum():,}")
        print(f"   • Average opening bid: ${df['opening_bid'].mean():,.0f}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Tip: Check your internet connection and try again")

if __name__ == "__main__":
    main()