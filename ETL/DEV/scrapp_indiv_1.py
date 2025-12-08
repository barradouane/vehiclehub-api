import pandas as pd
from bs4 import BeautifulSoup
import unicodedata
import requests
import time
from urllib.parse import urljoin


# Scrape from local HTML file
def scrapping_index_html(filepath):
  """Extract data from local HTML file"""
  print(f"[LOCAL] Scraping: {filepath}")
  try:
    with open(filepath) as file:
      soup = BeautifulSoup(file, "lxml")
    return extract_table_data(soup)
  except Exception as e:
    print(f"❌ Error: {e}")
    return []


# Scrape from URL
def scrapping_from_url(url, headers=None):
  """Extract data from internet URL
  
  Args:
    url: Website URL to scrape
    headers: HTTP headers (default: standard User-Agent)
  
  Returns:
    List of extracted data rows
  """
  if headers is None:
    headers = {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
  
  print(f"[WEB] Scraping: {url}")
  
  try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.content, "lxml")
    print(f"✅ Page loaded")
    
    return extract_table_data(soup)
  
  except requests.exceptions.MissingSchema:
    print(f"❌ Invalid URL: {url}")
  except requests.exceptions.ConnectionError:
    print(f"❌ Connection error: {url}")
  except requests.exceptions.Timeout:
    print(f"❌ Timeout: site took too long")
  except requests.exceptions.HTTPError as e:
    print(f"❌ HTTP Error: {e.response.status_code}")
  except Exception as e:
    print(f"❌ Error: {e}")
  
  return []


# Extract HTML tables
def extract_table_data(soup):
  """Parse HTML and extract table data"""
  tables = soup.find_all("tbody", class_=[
    "JScaracCarac1", "JScaracCarac2", "JScaracCarac3", 
    "JScaracCarac4", "JScaracCarac5", "JScaracCarac6"
  ])
  
  data = []
  
  for table in tables:
    rows = table.find_all("tr")
    for row in rows:
      cells = row.find_all("td")
      row_data = []
      for cell in cells:
        content = cell.get_text()
        # Normalize text: remove accents
        cleaned = unicodedata.normalize('NFKD', content).encode('ascii', 'ignore').decode('utf-8')
        row_data.append(cleaned.strip())
      
      if row_data:
        data.append(row_data)
  
  print(f"📊 {len(data)} rows extracted")
  return data


# Scrape multiple URLs
def scrapping_multiple_urls(urls_list, delay=2):
  """Scrape multiple URLs with delay between requests
  
  Args:
    urls_list: List of URLs
    delay: Delay in seconds between requests
  
  Returns:
    Dictionary with URLs as keys
  """
  all_data = {}
  
  for url in urls_list:
    print(f"\n--- Scraping {url} ---")
    data = scrapping_from_url(url)
    all_data[url] = data
    time.sleep(delay)
  
  return all_data


# Scrape paginated URL
def scrapping_paginated_urls(base_url, pages=5):
  """Scrape multiple pages of a website
  
  Args:
    base_url: URL with {page} placeholder
    pages: Number of pages to scrape
  
  Returns:
    List of all extracted data
  """
  all_data = []
  
  for page_num in range(1, pages + 1):
    url = base_url.format(page=page_num)
    print(f"\n--- Page {page_num}/{pages} ---")
    data = scrapping_from_url(url)
    all_data.extend(data)
    time.sleep(2)
  
  return all_data
