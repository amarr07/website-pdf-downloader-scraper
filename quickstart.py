#!/usr/bin/env python3
"""
Quick start script for the PDF scraper
This script will set up everything and run the scraper
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def main():
    print("=== PDF Scraper Quick Start ===")
    print("This script will set up and run the CEO Assam Electoral Roll PDF scraper")
    
    # Check if we're in the right directory
    if not os.path.exists("pdf_scraper.py"):
        print("Error: pdf_scraper.py not found. Please run this script from the scraper directory.")
        sys.exit(1)
    
    # Check if virtual environment exists
    if not os.path.exists("venv"):
        print("\nVirtual environment not found. Creating one...")
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    
    # Install requirements
    if not run_command("venv/bin/pip install -r requirements.txt", "Installing requirements"):
        sys.exit(1)
    
    # Run tests
    print("\nRunning setup tests...")
    if not run_command("venv/bin/python test_setup.py", "Running setup tests"):
        print("Warning: Some tests failed. The scraper might not work correctly.")
        response = input("Do you want to continue anyway? (y/n): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Ask user if they want to start scraping
    print("\n=== Setup Complete ===")
    print("The scraper is ready to run. This will:")
    print("- Download PDFs from all districts and constituencies")
    print("- Save files to ./downloads/ folder")
    print("- Take several hours to complete")
    
    response = input("\nDo you want to start scraping now? (y/n): ")
    if response.lower() == 'y':
        print("\nStarting PDF scraper...")
        print("You can stop the process anytime with Ctrl+C")
        print("The scraper will resume from where it left off if restarted")
        
        try:
            subprocess.run("venv/bin/python pdf_scraper.py", shell=True, check=True)
        except KeyboardInterrupt:
            print("\n\nScraping interrupted by user")
        except subprocess.CalledProcessError as e:
            print(f"\nScraping failed: {e}")
    else:
        print("\nTo start scraping later, run:")
        print("source venv/bin/activate && python pdf_scraper.py")

if __name__ == "__main__":
    main()
