#!/usr/bin/env python3
"""
Debug script to test PDF scraping on one specific district/constituency
"""

import os
import sys
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def test_specific_combination():
    """Test scraping for Kamrup > Boko (SC) which we know has data"""
    
    options = Options()
    options.add_argument('--window-size=1920,1080')
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        print("Navigating to page...")
        driver.get('https://ceoassam.nic.in/ERoll_2005/ER_2005.html')
        time.sleep(3)
        
        print("Selecting district: Kamrup")
        district_dropdown = driver.find_element(By.ID, 'districtSelect')
        Select(district_dropdown).select_by_value('kamrup')
        time.sleep(5)
        
        print("Selecting constituency: Boko (SC)")
        constituency_dropdown = driver.find_element(By.ID, 'acSelect')
        Select(constituency_dropdown).select_by_value('48')  # Boko (SC)
        time.sleep(5)
        
        print("Finding tables...")
        tables = driver.find_elements(By.TAG_NAME, 'table')
        print(f"Found {len(tables)} tables")
        
        # Find table with most rows
        data_table = None
        max_rows = 0
        
        for table_idx, table in enumerate(tables):
            rows = table.find_elements(By.TAG_NAME, 'tr')
            print(f"Table {table_idx + 1}: {len(rows)} rows")
            if len(rows) > max_rows:
                max_rows = len(rows)
                data_table = table
                
        if data_table:
            print(f"\nUsing table with {max_rows} rows")
            rows = data_table.find_elements(By.TAG_NAME, 'tr')
            
            pdf_count = 0
            for i, row in enumerate(rows[:10]):  # Check first 10 rows
                cells = row.find_elements(By.TAG_NAME, 'td')
                if len(cells) >= 3:
                    col_a = cells[0].text.strip()
                    col_b = cells[1].text.strip() 
                    col_c_links = cells[2].find_elements(By.TAG_NAME, 'a')
                    
                    pdf_links = []
                    for link in col_c_links:
                        href = link.get_attribute('href')
                        if href and ('pdf' in href.lower() or href.lower().endswith('.pdf')):
                            pdf_links.append(href)
                            
                    if col_b and col_b.lower() not in ['polling station', 'sl no', 'sl.no']:
                        print(f"Row {i+1}: A='{col_a}' B='{col_b}' PDFs={len(pdf_links)}")
                        if pdf_links:
                            print(f"  PDF URLs: {pdf_links}")
                            pdf_count += len(pdf_links)
                            
            print(f"\nTotal PDFs found: {pdf_count}")
            
        else:
            print("No data table found!")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        driver.quit()

if __name__ == "__main__":
    test_specific_combination()
