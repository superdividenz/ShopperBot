"""eBay scraper implementation."""
from typing import List
import urllib.parse

from models import PriceListing, Platform, ListingType
from scrapers.base_scraper import BaseScraper


class EbayScraper(BaseScraper):
    """Scraper for eBay."""
    
    def __init__(self):
        super().__init__(Platform.EBAY)
        self.base_url = "https://www.ebay.com"
    
    def search_buy(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for items to buy on eBay."""
        return self._search(query, max_results, ListingType.BUY)
    
    def search_sell(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for sold items on eBay to gauge selling price."""
        return self._search(query, max_results, ListingType.SELL, sold=True)
    
    def _search(self, query: str, max_results: int, listing_type: ListingType, sold: bool = False) -> List[PriceListing]:
        """Internal search method."""
        listings = []
        
        # Build search URL
        encoded_query = urllib.parse.quote(query)
        url = f"{self.base_url}/sch/i.html?_nkw={encoded_query}"
        
        if sold:
            # Search for sold/completed listings
            url += "&LH_Sold=1&LH_Complete=1"
        
        soup = self._get_soup(url)
        if not soup:
            return listings
        
        # Find all item listings
        items = soup.select('.s-item')
        
        for item in items[:max_results]:
            try:
                # Title
                title_elem = item.select_one('.s-item__title')
                if not title_elem or 'Shop on eBay' in title_elem.get_text():
                    continue
                title = title_elem.get_text(strip=True)
                
                # Price
                price_elem = item.select_one('.s-item__price')
                if not price_elem:
                    continue
                price_text = price_elem.get_text(strip=True)
                price = self._parse_price(price_text)
                
                # URL
                link_elem = item.select_one('.s-item__link')
                url = link_elem.get('href', '') if link_elem else ''
                
                # Shipping
                shipping_elem = item.select_one('.s-item__shipping')
                shipping_cost = 0.0
                if shipping_elem:
                    shipping_text = shipping_elem.get_text(strip=True)
                    if 'Free' not in shipping_text:
                        shipping_cost = self._parse_price(shipping_text)
                
                # Condition
                condition_elem = item.select_one('.SECONDARY_INFO')
                condition = condition_elem.get_text(strip=True) if condition_elem else 'Unknown'
                
                # Image
                img_elem = item.select_one('.s-item__image-img')
                image_url = img_elem.get('src', '') if img_elem else None
                
                listing = PriceListing(
                    platform=self.platform,
                    listing_type=listing_type,
                    title=title,
                    price=price,
                    url=url,
                    condition=condition,
                    shipping_cost=shipping_cost,
                    image_url=image_url
                )
                
                listings.append(listing)
                
            except Exception as e:
                print(f"Error parsing eBay item: {e}")
                continue
        
        return listings
