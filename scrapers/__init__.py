"""Scraper factory and manager."""
from typing import List, Dict
from scrapers.base_scraper import BaseScraper
from scrapers.ebay_scraper import EbayScraper
from scrapers.amazon_scraper import AmazonScraper
from scrapers.walmart_scraper import WalmartScraper


class ScraperManager:
    """Manages all platform scrapers."""
    
    def __init__(self):
        self.scrapers: Dict[str, BaseScraper] = {
            'ebay': EbayScraper(),
            'amazon': AmazonScraper(),
            'walmart': WalmartScraper(),
        }
    
    def get_scraper(self, platform: str) -> BaseScraper:
        """Get scraper for specific platform."""
        return self.scrapers.get(platform.lower())
    
    def get_all_scrapers(self) -> List[BaseScraper]:
        """Get all available scrapers."""
        return list(self.scrapers.values())
