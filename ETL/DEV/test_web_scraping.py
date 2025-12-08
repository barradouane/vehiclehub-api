#!/usr/bin/env python3
"""
Test script to verify web scraping works
Tests if we can fetch data from automotive websites
"""

import requests
from bs4 import BeautifulSoup
import json
import sys

# Test URLs for vehicle data
TEST_URLS = [
    "https://www.caradisiac.com/fiches-techniques/",
    "https://www.automobile-magazine.fr/",
    "https://www.largus.fr/",
]

def test_url(url):
    """Test if a URL is accessible and returns data"""
    print(f"\n🔍 Testing: {url}")
    print("-" * 50)
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        print(f"✅ Status Code: {response.status_code}")
        print(f"✅ Content Length: {len(response.content)} bytes")
        
        # Try to parse HTML
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Count various elements
        tables = soup.find_all('table')
        divs = soup.find_all('div', limit=5)
        
        print(f"✅ Found {len(tables)} tables")
        print(f"✅ Page title: {soup.title.string if soup.title else 'No title'}")
        
        # Show first 200 chars of page
        text = soup.get_text()[:200]
        print(f"✅ Page content preview: {text}...")
        
        return True
        
    except requests.exceptions.Timeout:
        print(f"❌ Timeout: Server took too long to respond")
        return False
    except requests.exceptions.ConnectionError:
        print(f"❌ Connection Error: Could not connect to server")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e.response.status_code}")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def main():
    print("🚀 Web Scraping Test")
    print("=" * 50)
    print(f"Testing {len(TEST_URLS)} URLs...\n")
    
    results = []
    for url in TEST_URLS:
        success = test_url(url)
        results.append({"url": url, "success": success})
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Summary:")
    successful = sum(1 for r in results if r['success'])
    print(f"✅ Successful: {successful}/{len(TEST_URLS)}")
    
    if successful == 0:
        print("\n⚠️  No URLs returned data. Possible causes:")
        print("   1. No internet connection")
        print("   2. Websites are blocking requests")
        print("   3. Websites require authentication")
        sys.exit(1)
    else:
        print("\n✅ Web scraping is working!")
        sys.exit(0)


if __name__ == "__main__":
    main()
