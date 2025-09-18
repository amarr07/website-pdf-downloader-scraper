#!/usr/bin/env python3
"""
PDF Scraper for CEO Assam Electoral Roll 2005
Scrapes and downloads all PDFs from https://ceoassam.nic.in/ERoll_2005/ER_2005.html
"""

import os
import re
import time
import random
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from urllib.parse import urljoin, urlparse
import logging

# Import configuration
try:
    from config import *
except ImportError:
    # Fallback configuration if config.py is not found
    BASE_URL = "https://ceoassam.nic.in/ERoll_2005/ER_2005.html"
    DOWNLOADS_DIR = "./downloads"
    MIN_DELAY = 3
    MAX_DELAY = 10
    PAGE_LOAD_TIMEOUT = 30
    ELEMENT_WAIT_TIMEOUT = 30
    HEADLESS_MODE = False
    DISTRICT_DROPDOWN_ID = "districtSelect"
    CONSTITUENCY_DROPDOWN_ID = "acSelect"
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    REQUEST_TIMEOUT = 30
    SKIP_EXISTING_FILES = True

# Setup logging
logging.basicConfig(level=getattr(logging, LOG_LEVEL), format=LOG_FORMAT)
logger = logging.getLogger(__name__)

class PDFScraper:
    def __init__(self, base_url=BASE_URL, downloads_dir=DOWNLOADS_DIR):
        self.base_url = base_url
        self.downloads_dir = downloads_dir
        self.driver = None
        self.wait = None
        
        # Create downloads directory
        os.makedirs(downloads_dir, exist_ok=True)
        
    def setup_driver(self):
        """Setup Chrome WebDriver with appropriate options"""
        from selenium.webdriver.chrome.options import Options
        
        options = Options()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument(f'--window-size={WINDOW_SIZE}')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        if HEADLESS_MODE:
            options.add_argument('--headless')
        
        try:
            # Use webdriver-manager to automatically download and manage ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Execute script to remove webdriver property
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            self.wait = WebDriverWait(self.driver, ELEMENT_WAIT_TIMEOUT)
            logger.info("Chrome WebDriver initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize WebDriver: {e}")
            raise
            
    def sanitize_filename(self, filename):
        """Sanitize filename by replacing special characters with underscores"""
        # Remove HTML tags if any
        filename = re.sub('<.*?>', '', filename)
        # Replace special characters and spaces with underscores
        filename = re.sub(r'[^\w\-_\.]', '_', filename)
        # Remove multiple consecutive underscores
        filename = re.sub(r'_+', '_', filename)
        # Remove leading/trailing underscores
        filename = filename.strip('_')
        return filename
        
    def download_pdf(self, pdf_url, filepath):
        """Download PDF from URL and save to filepath"""
        try:
            # Make the URL absolute if it's relative
            if not pdf_url.startswith('http'):
                pdf_url = urljoin(self.base_url, pdf_url)
                
            logger.info(f"Downloading PDF from: {pdf_url}")
            
            headers = {
                'User-Agent': USER_AGENT
            }
            
            response = requests.get(pdf_url, headers=headers, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            logger.info(f"Successfully downloaded: {filepath}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to download PDF from {pdf_url}: {e}")
            return False
            
    def wait_for_dropdown_population(self, dropdown_element, min_options=2):
        """Wait for dropdown to be populated with options"""
        for _ in range(30):  # Wait up to 30 seconds
            try:
                select = Select(dropdown_element)
                if len(select.options) >= min_options:
                    return True
                time.sleep(1)
            except Exception:
                time.sleep(1)
        return False
        
    def get_dropdown_options(self, dropdown_element):
        """Get all options from dropdown excluding default/select options"""
        try:
            select = Select(dropdown_element)
            options = []
            
            for option in select.options:
                option_text = option.text.strip()
                option_value = option.get_attribute('value').strip()
                
                # Skip default/select options
                if (option_text.lower() in ['select', 'select district', 'select constituency', '-- select --'] or
                    option_value in ['', '0', '-1'] or
                    option_text == ''):
                    continue
                    
                options.append((option_value, option_text))
                
            return options
        except Exception as e:
            logger.error(f"Error getting dropdown options: {e}")
            return []
            
    def scrape_table_pdfs(self, district_name, constituency_name):
        """Scrape PDFs from the loaded table"""
        try:
            # Wait for page to load and find tables
            time.sleep(3)
            tables = self.driver.find_elements(By.TAG_NAME, "table")
            
            logger.info(f"Found {len(tables)} tables on page for {district_name} - {constituency_name}")
            
            # Find the table with the most rows (likely the data table)
            data_table = None
            max_rows = 0
            
            for table_idx, table in enumerate(tables):
                rows = table.find_elements(By.TAG_NAME, "tr")
                logger.debug(f"Table {table_idx + 1} has {len(rows)} rows")
                if len(rows) > max_rows:
                    max_rows = len(rows)
                    data_table = table
                    
            if not data_table or max_rows < 2:
                logger.warning(f"No data table found for {district_name} - {constituency_name}")
                return 0
                
            logger.info(f"Using table with {max_rows} rows for {district_name} - {constituency_name}")
            
            # Find all table rows
            rows = data_table.find_elements(By.TAG_NAME, "tr")
            
            pdf_count = 0
            
            for row_idx, row in enumerate(rows):
                try:
                    cells = row.find_elements(By.TAG_NAME, "td")
                    
                    # Skip if not enough columns
                    if len(cells) < 3:
                        continue
                        
                    # Get polling station name from column B (second column)
                    polling_station_cell = cells[1]
                    polling_station_name = polling_station_cell.text.strip()
                    
                    # Skip if no polling station name or if it's a header
                    if not polling_station_name or polling_station_name.lower() in ['polling station', 'sl no', 'sl.no', 'serial no']:
                        continue
                        
                    # Get PDF links from column C (third column)
                    pdf_links_cell = cells[2]
                    pdf_links = pdf_links_cell.find_elements(By.TAG_NAME, "a")
                    
                    logger.debug(f"Row {row_idx + 1}: Station='{polling_station_name}', Links={len(pdf_links)}")
                    
                    for link_idx, link in enumerate(pdf_links):
                        try:
                            pdf_url = link.get_attribute('href')
                            if not pdf_url:
                                continue
                                
                            # Check if it's a PDF link (could be relative or absolute)
                            if not (pdf_url.lower().endswith('.pdf') or 'pdf' in pdf_url.lower()):
                                continue
                                
                            # Create filename from polling station name
                            sanitized_station_name = self.sanitize_filename(polling_station_name)
                            sanitized_district = self.sanitize_filename(district_name)
                            sanitized_constituency = self.sanitize_filename(constituency_name)
                            
                            # If multiple PDFs in same row, add index
                            if len(pdf_links) > 1:
                                filename = f"{sanitized_station_name}_{link_idx + 1}.pdf"
                            else:
                                filename = f"{sanitized_station_name}.pdf"
                                
                            # Create full file path
                            filepath = os.path.join(
                                self.downloads_dir,
                                sanitized_district,
                                sanitized_constituency,
                                filename
                            )
                            
                            # Skip if file already exists
                            if SKIP_EXISTING_FILES and os.path.exists(filepath):
                                logger.info(f"File already exists, skipping: {filepath}")
                                continue
                                
                            # Download the PDF
                            if self.download_pdf(pdf_url, filepath):
                                pdf_count += 1
                                
                        except Exception as e:
                            logger.error(f"Error processing PDF link {link_idx} in row {row_idx}: {e}")
                            
                except Exception as e:
                    logger.error(f"Error processing row {row_idx}: {e}")
                    
            logger.info(f"Downloaded {pdf_count} PDFs for {district_name} - {constituency_name}")
            return pdf_count
            
        except Exception as e:
            logger.error(f"Error scraping table for {district_name} - {constituency_name}: {e}")
            return 0
            
    def scrape_all_pdfs(self):
        """Main method to scrape all PDFs from all district-constituency combinations"""
        try:
            logger.info("Starting PDF scraping process...")
            
            # Setup driver and navigate to page
            self.setup_driver()
            logger.info(f"Navigating to: {self.base_url}")
            self.driver.get(self.base_url)
            
            # Wait for page to load
            time.sleep(5)
            
            # Find district dropdown
            district_dropdown = self.wait.until(
                EC.presence_of_element_located((By.ID, DISTRICT_DROPDOWN_ID))
            )
            
            # Get all district options
            district_options = self.get_dropdown_options(district_dropdown)
            logger.info(f"Found {len(district_options)} districts to process")
            
            total_pdfs = 0
            
            for dist_idx, (district_value, district_name) in enumerate(district_options):
                logger.info(f"\n=== Processing District {dist_idx + 1}/{len(district_options)}: {district_name} ===")
                
                try:
                    # Select district
                    district_dropdown = self.driver.find_element(By.ID, DISTRICT_DROPDOWN_ID)
                    Select(district_dropdown).select_by_value(district_value)
                    
                    # Wait for constituency dropdown to populate
                    constituency_dropdown = self.wait.until(
                        EC.presence_of_element_located((By.ID, CONSTITUENCY_DROPDOWN_ID))
                    )
                    
                    # Wait for it to be populated with options
                    if not self.wait_for_dropdown_population(constituency_dropdown):
                        logger.warning(f"Constituency dropdown not populated for district: {district_name}")
                        continue
                        
                    # Get all constituency options
                    constituency_options = self.get_dropdown_options(constituency_dropdown)
                    logger.info(f"Found {len(constituency_options)} constituencies in {district_name}")
                    
                    for const_idx, (constituency_value, constituency_name) in enumerate(constituency_options):
                        logger.info(f"Processing Constituency {const_idx + 1}/{len(constituency_options)}: {constituency_name}")
                        
                        try:
                            # Select constituency
                            constituency_dropdown = self.driver.find_element(By.ID, CONSTITUENCY_DROPDOWN_ID)
                            Select(constituency_dropdown).select_by_value(constituency_value)
                            
                            # Wait for table to load
                            time.sleep(3)
                            
                            # Scrape PDFs from the table
                            pdf_count = self.scrape_table_pdfs(district_name, constituency_name)
                            total_pdfs += pdf_count
                            
                            # Random delay between requests
                            delay = random.uniform(MIN_DELAY, MAX_DELAY)
                            logger.info(f"Waiting {delay:.1f} seconds before next request...")
                            time.sleep(delay)
                            
                        except Exception as e:
                            logger.error(f"Error processing constituency {constituency_name}: {e}")
                            
                except Exception as e:
                    logger.error(f"Error processing district {district_name}: {e}")
                    
            logger.info(f"\n=== Scraping completed! Total PDFs downloaded: {total_pdfs} ===")
            
        except Exception as e:
            logger.error(f"Critical error in scraping process: {e}")
            
        finally:
            if self.driver:
                self.driver.quit()
                logger.info("WebDriver closed")

def main():
    """Main function to run the scraper"""
    scraper = PDFScraper()
    scraper.scrape_all_pdfs()

if __name__ == "__main__":
    main()
