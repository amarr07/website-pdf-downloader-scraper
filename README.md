# CEO Assam Electoral Roll 2005 PDF Scraper

A Python-based web scraper that automatically downloads all PDFs from the CEO Assam Electoral Roll 2005 website using Selenium and Requests.

## 🎯 Overview

This scraper automates the process of:
1. Navigating through all districts in the dropdown
2. Selecting each constituency for every district
3. Extracting PDF links from the resulting tables
4. Downloading and organizing PDFs by district and constituency

**Target Website:** https://ceoassam.nic.in/ERoll_2005/ER_2005.html

## ✨ Features

- **🔄 Automated Navigation**: Handles dynamic dropdowns and AJAX loading
- **📁 Smart Organization**: Files saved as `downloads/<district>/<constituency>/<polling_station>.pdf`
- **🛡️ Robust Error Handling**: Continues on failures, logs issues
- **⚡ Resume Capability**: Skips already downloaded files
- **🎲 Rate Limiting**: Random delays (3-10s) to respect server resources
- **📊 Progress Tracking**: Real-time logging of progress
- **🧹 Filename Sanitization**: Handles special characters properly
- **🔧 Configurable**: Easy customization via config file

## 📋 Requirements

- Python 3.7+
- Google Chrome browser
- Internet connection
- ~GB of free disk space (estimated total download size)

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
git clone <your-repo-url>
cd ceo-assam-pdf-scraper
python3 quickstart.py
```

### Option 2: Manual Setup
```bash
git clone <your-repo-url>
cd ceo-assam-pdf-scraper

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python pdf_scraper.py
```

### Option 3: Using Setup Script
```bash
./setup.sh
source venv/bin/activate
python pdf_scraper.py
```

## 📁 Project Structure

```
ceo-assam-pdf-scraper/
├── pdf_scraper.py          # Main scraper script
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── quickstart.py          # Automated setup and run
├── setup.sh              # Bash setup script
├── test_setup.py         # Setup verification tests
├── debug_scraper.py      # Debug utilities
├── README.md             # This file
├── .gitignore           # Git ignore rules
└── downloads/           # Downloaded PDFs (created during run)
    ├── District_1/
    │   ├── Constituency_1/
    │   │   ├── Polling_Station_1.pdf
    │   │   └── ...
    │   └── ...
    └── ...
```

## ⚙️ Configuration

Customize the scraper behavior by editing `config.py`:

```python
# Download settings
DOWNLOADS_DIR = "./downloads"
SKIP_EXISTING_FILES = True

# Timing settings (in seconds)
MIN_DELAY = 3
MAX_DELAY = 10
PAGE_LOAD_TIMEOUT = 30

# Browser settings
HEADLESS_MODE = False  # Set to True for background operation

# Logging
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
```

## 🧪 Testing

Verify your setup before running the full scraper:

```bash
python test_setup.py
```

This will test:
- ✅ Website accessibility
- ✅ Selenium WebDriver setup
- ✅ Target page element detection

## 📊 Expected Results

- **Districts**: 27+ districts available
- **Constituencies**: Varies per district (3-15 typically)
- **Total PDFs**: Estimated 10,000+ files
- **File Size**: Varies (typically 1-5MB per PDF)
- **Runtime**: Several hours depending on connection speed
- **Organization**: Files organized by district → constituency → polling station

## 🔧 Troubleshooting

### Common Issues

1. **ChromeDriver not found**
   - The scraper auto-downloads ChromeDriver
   - Ensure Google Chrome is installed

2. **Connection timeouts**
   - Check internet connection
   - Increase timeout values in config.py

3. **Zero PDFs downloaded**
   - Run `debug_scraper.py` to test specific combinations
   - Check if website structure has changed

4. **Permission errors**
   - Ensure write permissions in project directory
   - Run with appropriate user permissions

### Debug Mode

For detailed debugging, run:
```bash
python debug_scraper.py  # Tests one district/constituency combination
```

## 📝 Logging

The scraper provides detailed logging:
- Progress updates for each district/constituency
- Download status for each PDF
- Error messages for failed operations
- Summary statistics

Example output:
```
2025-09-18 12:47:21 - INFO - Found 27 districts to process
2025-09-18 12:47:21 - INFO - === Processing District 1/27: Karimganj ===
2025-09-18 12:47:22 - INFO - Found 5 constituencies in Karimganj
2025-09-18 12:47:22 - INFO - Processing Constituency 1/5: Ratabari
2025-09-18 12:47:25 - INFO - Downloaded 150 PDFs for Karimganj - Ratabari
```

## 🛑 Stopping and Resuming

- **Stop**: Press `Ctrl+C` to interrupt
- **Resume**: Simply run the script again - it will skip existing files

## ⚖️ Legal and Ethical Considerations

- This scraper is for educational and research purposes
- Respects server resources with appropriate delays
- Downloads only publicly available documents
- Please comply with the website's terms of service
- Use responsibly and don't overload the server

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add improvement'`)
4. Push to branch (`git push origin feature/improvement`)
5. Create a Pull Request

## 📄 License

This project is released under the MIT License. See LICENSE file for details.

## 🙏 Acknowledgments

- CEO Assam for providing public access to electoral roll data
- Selenium WebDriver team for the automation framework
- ChromeDriver team for the browser automation

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Run `test_setup.py` to verify your environment
3. Open an issue on GitHub with:
   - Your operating system
   - Python version
   - Error messages/logs
   - Steps to reproduce

---

**⚠️ Disclaimer**: This tool is provided as-is for educational purposes. Users are responsible for complying with applicable laws and the target website's terms of service.
