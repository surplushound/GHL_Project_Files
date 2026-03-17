import requests

def check_beenverified_robots():
    """Check BeenVerified's robots.txt to see what's allowed."""
    robots_url = "https://www.beenverified.com/robots.txt"
    
    try:
        response = requests.get(robots_url, timeout=10)
        if response.status_code == 200:
            print("🔍 BeenVerified Robots.txt Found:")
            print("=" * 50)
            print(response.text)
            print("=" * 50)
            
            # Analyze what's allowed/disallowed
            if "Disallow: /" in response.text:
                print("❌ STRICT: BeenVerified disallows ALL scraping")
            elif "Disallow:" in response.text:
                print("⚠️ RESTRICTED: Some paths are disallowed")
            else:
                print("✅ PERMISSIVE: No specific disallowances found")
                
        else:
            print(f"❌ Could not access robots.txt (Status: {response.status_code})")
            
    except Exception as e:
        print(f"❌ Error checking robots.txt: {e}")

# Check multiple background check sites
def check_all_robots_txt():
    """Check robots.txt for multiple background check sites."""
    sites = {
        "BeenVerified": "https://www.beenverified.com/robots.txt",
        "Spokeo": "https://www.spokeo.com/robots.txt", 
        "WhitePages": "https://www.whitepages.com/robots.txt",
        "TruthFinder": "https://www.truthfinder.com/robots.txt",
        "InstantCheckmate": "https://www.instantcheckmate.com/robots.txt"
    }
    
    for name, url in sites.items():
        print(f"\n🔍 Checking {name}...")
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                if "Disallow: /" in response.text:
                    print(f"   ❌ {name}: STRICT - Disallows all scraping")
                elif "Disallow:" in response.text:
                    print(f"   ⚠️ {name}: RESTRICTED - Some paths blocked")
                else:
                    print(f"   ✅ {name}: PERMISSIVE - No major restrictions")
            else:
                print(f"   ❌ {name}: Cannot access robots.txt")
        except Exception as e:
            print(f"   ❌ {name}: Error - {e}")

# Run the checks
if __name__ == "__main__":
    print("🤖 Background Check Sites Robots.txt Analysis")
    print("=" * 60)
    check_all_robots_txt()