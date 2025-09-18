#!/usr/bin/env python3
"""
Test script to verify the scraper setup and check the target website
"""

import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_website_access():
    """Test if the target website is accessible"""
    try:
        url = "https://ceoassam.nic.in/ERoll_2005/ER_2005.html"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        logger.info(f"✓ Website is accessible: {url}")
        return True
    except Exception as e:
        logger.error(f"✗ Cannot access website: {e}")
        return False

def test_selenium_setup():
    """Test if Selenium and ChromeDriver are working"""
    try:
        options = Options()
        options.add_argument('--headless')  # Run in headless mode for testing
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        driver.get("https://www.google.com")
        title = driver.title
        driver.quit()
        
        logger.info(f"✓ Selenium setup working. Test page title: {title}")
        return True
    except Exception as e:
        logger.error(f"✗ Selenium setup failed: {e}")
        return False

def test_target_page_elements():
    """Test if we can find the expected elements on the target page"""
    try:
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        wait = WebDriverWait(driver, 30)
        
        url = "https://ceoassam.nic.in/ERoll_2005/ER_2005.html"
        driver.get(url)
        
        # Try to find the district dropdown
        district_dropdown = wait.until(
            EC.presence_of_element_located((By.ID, "districtSelect"))
        )
        logger.info("✓ Found district dropdown")
        
        # Try to find the constituency dropdown
        constituency_dropdown = driver.find_element(By.ID, "acSelect")
        logger.info("✓ Found constituency dropdown")
        
        driver.quit()
        logger.info("✓ Target page elements found successfully")
        return True
        
    except Exception as e:
        logger.error(f"✗ Could not find expected elements: {e}")
        return False

def main():
    """Run all tests"""
    logger.info("=== Running PDF Scraper Setup Tests ===")
    
    tests = [
        ("Website Accessibility", test_website_access),
        ("Selenium Setup", test_selenium_setup),
        ("Target Page Elements", test_target_page_elements),
    ]
    
    results = []
    for test_name, test_func in tests:
        logger.info(f"\nRunning: {test_name}")
        success = test_func()
        results.append((test_name, success))
    
    logger.info("\n=== Test Results ===")
    all_passed = True
    for test_name, success in results:
        status = "PASS" if success else "FAIL"
        logger.info(f"{test_name}: {status}")
        if not success:
            all_passed = False
    
    if all_passed:
        logger.info("\n✓ All tests passed! The scraper should work correctly.")
        logger.info("You can now run: python pdf_scraper.py")
    else:
        logger.error("\n✗ Some tests failed. Please check the errors above.")

if __name__ == "__main__":
    main()
