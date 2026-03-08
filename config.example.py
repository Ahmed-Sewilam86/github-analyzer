import sys
from pathlib import Path

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).resolve().parent

# GitHub API
API_BASE_URL = "https://api.github.com"

# Search settings
SEARCH_QUERY = "python automation"
SEARCH_LOCATION = "worldwide"
MAX_RESULTS = 10

# Output
OUTPUT_FILE = BASE_DIR / "github_report.xlsx"
LOG_FILE = BASE_DIR / "automation.log"