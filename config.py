# Configuration file for PDF scraper

# Target website URL
BASE_URL = "https://ceoassam.nic.in/ERoll_2005/ER_2005.html"

# Download settings
DOWNLOADS_DIR = "./downloads"
SKIP_EXISTING_FILES = True

# Timing settings (in seconds)
MIN_DELAY = 3
MAX_DELAY = 10
PAGE_LOAD_TIMEOUT = 30
ELEMENT_WAIT_TIMEOUT = 30

# Browser settings
HEADLESS_MODE = False  # Set to True to run browser in background
WINDOW_SIZE = "1920,1080"

# Dropdown element selectors
DISTRICT_DROPDOWN_ID = "districtSelect"
CONSTITUENCY_DROPDOWN_ID = "acSelect"

# Logging settings
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"

# Advanced settings
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
REQUEST_TIMEOUT = 30

# File naming
SANITIZE_FILENAMES = True
MAX_FILENAME_LENGTH = 255
