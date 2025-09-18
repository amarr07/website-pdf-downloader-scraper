# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2025-09-18

### Added
- Initial release of CEO Assam Electoral Roll 2005 PDF Scraper
- Automated dropdown navigation for districts and constituencies
- PDF download functionality with organized file structure
- Smart table detection and PDF extraction
- Progress logging and error handling
- Resume capability (skips existing files)
- Rate limiting with random delays
- Configuration system via config.py
- Comprehensive test suite
- Debug utilities
- Multiple setup options (quickstart, manual, script)
- Detailed documentation

### Features
- Support for 27+ districts and their constituencies
- Automatic ChromeDriver management
- Filename sanitization
- Configurable delays and timeouts
- Headless browser support
- Comprehensive logging system
- Cross-platform compatibility (Windows, macOS, Linux)

### Technical Details
- Built with Selenium WebDriver for browser automation
- Uses Requests library for efficient PDF downloads
- Python 3.7+ compatibility
- Virtual environment support
- Git-ready with .gitignore for PDF exclusion
