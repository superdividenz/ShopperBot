"""Walmart scraper implementation."""
from typing import List
import urllib.parse

from models import PriceListing, Platform, ListingType
from scrapers.base_scraper import BaseScraper


class WalmartScraper(BaseScraper):
    """Scraper for Walmart."""
    
    def __init__(self):
        super().__init__(Platform.WALMART)
        self.base_url = "https://www.walmart.com"
    
    def search_buy(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for items to buy on Walmart."""
        listings = []
        
        # Build search URL
        encoded_query = urllib.parse.quote(query)
        url = f"{self.base_url}/search?q={encoded_query}"
        
        soup = self._get_soup(url)
        if not soup:
            return listings
        
        # Walmart uses dynamic loading, so basic scraping may be limited
        # This is a simplified version - may need Selenium for full functionality
        items = soup.select('[data-testid="list-view"]')
        
        for item in items[:max_results]:
            try:
                # Title
                title_elem = item.select_one('[data-automation-id="product-title"]')
                if not title_elem:
                    continue
                title = title_elem.get_text(strip=True)
                
                # Price
                price_elem = item.select_one('[itemprop="price"]')
                if not price_elem:
                    continue
                price = self._parse_price(price_elem.get('content', '0'))
                
                # URL
                link_elem = item.select_one('a[link-identifier]')
                url = self.base_url + link_elem.get('href', '') if link_elem else ''
                
                listing = PriceListing(
                    platform=self.platform,
                    listing_type=ListingType.BUY,
                    title=title,
                    price=price,
                    url=url,
                    condition='New',
                    shipping_cost=0.0
                )
                
                listings.append(listing)
                
            except Exception as e:
                print(f"Error parsing Walmart item: {e}")
                continue
        
        return listings
    
    def search_sell(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Walmart doesn't have a consumer selling marketplace."""
        return []
