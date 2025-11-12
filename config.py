"""Configuration settings for ShopperBot."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base directory
BASE_DIR = Path(__file__).parent

# API Keys
EBAY_APP_ID = os.getenv('EBAY_APP_ID', '')
EBAY_CERT_ID = os.getenv('EBAY_CERT_ID', '')
AMAZON_API_KEY = os.getenv('AMAZON_API_KEY', '')

# Bot settings
MAX_RESULTS_PER_PLATFORM = int(os.getenv('MAX_RESULTS_PER_PLATFORM', 10))
CACHE_DURATION_HOURS = int(os.getenv('CACHE_DURATION_HOURS', 24))
MIN_PROFIT_MARGIN = float(os.getenv('MIN_PROFIT_MARGIN', 10.0))

# Database
DB_PATH = BASE_DIR / 'data' / 'shopperbot.db'

# Cache directory
CACHE_DIR = BASE_DIR / 'cache'
CACHE_DIR.mkdir(exist_ok=True)

# Data directory
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)

# User agent for web scraping
USER_AGENT = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

# Buying platforms
BUY_PLATFORMS = [
    'amazon',
    'ebay',
    'walmart',
    'target',
]

# Selling platforms
SELL_PLATFORMS = [
    'ebay',
    'facebook_marketplace',
    'craigslist',
    'mercari',
]
