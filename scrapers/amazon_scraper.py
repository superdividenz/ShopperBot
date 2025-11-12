"""Amazon scraper implementation."""
from typing import List
import urllib.parse

from models import PriceListing, Platform, ListingType
from scrapers.base_scraper import BaseScraper


class AmazonScraper(BaseScraper):
    """Scraper for Amazon."""
    
    def __init__(self):
        super().__init__(Platform.AMAZON)
        self.base_url = "https://www.amazon.com"
    
    def search_buy(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Search for items to buy on Amazon."""
        listings = []
        
        # Build search URL
        encoded_query = urllib.parse.quote(query)
        url = f"{self.base_url}/s?k={encoded_query}"
        
        soup = self._get_soup(url)
        if not soup:
            return listings
        
        # Find all product listings
        items = soup.select('[data-component-type="s-search-result"]')
        
        for item in items[:max_results]:
            try:
                # Title
                title_elem = item.select_one('h2 a span')
                if not title_elem:
                    continue
                title = title_elem.get_text(strip=True)
                
                # Price
                price_elem = item.select_one('.a-price .a-offscreen')
                if not price_elem:
                    continue
                price_text = price_elem.get_text(strip=True)
                price = self._parse_price(price_text)
                
                # URL
                link_elem = item.select_one('h2 a')
                url = self.base_url + link_elem.get('href', '') if link_elem else ''
                
                # Rating
                rating_elem = item.select_one('.a-icon-star-small .a-icon-alt')
                rating = None
                if rating_elem:
                    rating_text = rating_elem.get_text(strip=True)
                    try:
                        rating = float(rating_text.split()[0])
                    except:
                        pass
                
                # Image
                img_elem = item.select_one('.s-image')
                image_url = img_elem.get('src', '') if img_elem else None
                
                listing = PriceListing(
                    platform=self.platform,
                    listing_type=ListingType.BUY,
                    title=title,
                    price=price,
                    url=url,
                    condition='New',
                    shipping_cost=0.0,  # Prime typically free
                    seller_rating=rating,
                    image_url=image_url
                )
                
                listings.append(listing)
                
            except Exception as e:
                print(f"Error parsing Amazon item: {e}")
                continue
        
        return listings
    
    def search_sell(self, query: str, max_results: int = 10) -> List[PriceListing]:
        """Amazon doesn't support individual selling in the same way."""
        # Could potentially use Amazon trade-in API or third-party seller data
        return []
