"""Base scraper interface for all platforms."""
from abc import ABC, abstractmethod
from typing import List
import requests
from bs4 import BeautifulSoup
import time
import random

from models import PriceListing, Platform, ListingType
from config import USER_AGENT


class BaseScraper(ABC):
    """Base class for all platform scrapers."""
    
    def __init__(self, platform: Platform):
        self.platform = platform
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': USER_AGENT})
    
    @abstractmethod
    def search_buy(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for items to buy on this platform."""
        pass
    
    @abstractmethod
    def search_sell(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for items being sold on this platform."""
        pass
    
    def _random_delay(self, min_seconds: float = 1.0, max_seconds: float = 3.0):
        """Add random delay to avoid rate limiting."""
        time.sleep(random.uniform(min_seconds, max_seconds))
    
    def _parse_price(self, price_str: str) -> float:
        """Parse price string to float."""
        if not price_str:
            return 0.0
        
        # Remove common currency symbols and text
        price_str = price_str.replace('$', '').replace('USD', '').replace(',', '')
        price_str = price_str.strip()
        
        try:
            return float(price_str)
        except (ValueError, AttributeError):
            return 0.0
    
    def _get_soup(self, url: str) -> BeautifulSoup:
        """Get BeautifulSoup object from URL."""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'lxml')
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None
