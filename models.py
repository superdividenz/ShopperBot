"""Data models for ShopperBot."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from enum import Enum


class Platform(Enum):
    """Supported platforms."""
    AMAZON = "amazon"
    EBAY = "ebay"
    WALMART = "walmart"
    TARGET = "target"
    FACEBOOK = "facebook_marketplace"
    CRAIGSLIST = "craigslist"
    MERCARI = "mercari"


class ListingType(Enum):
    """Type of listing."""
    BUY = "buy"
    SELL = "sell"


@dataclass
class PriceListing:
    """Represents a price listing from any platform."""
    platform: Platform
    listing_type: ListingType
    title: str
    price: float
    url: str
    condition: Optional[str] = None
    shipping_cost: Optional[float] = 0.0
    location: Optional[str] = None
    seller_rating: Optional[float] = None
    timestamp: datetime = None
    image_url: Optional[str] = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    @property
    def total_cost(self) -> float:
        """Total cost including shipping."""
        return self.price + (self.shipping_cost or 0.0)
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            'platform': self.platform.value,
            'listing_type': self.listing_type.value,
            'title': self.title,
            'price': self.price,
            'url': self.url,
            'condition': self.condition,
            'shipping_cost': self.shipping_cost,
            'location': self.location,
            'seller_rating': self.seller_rating,
            'timestamp': self.timestamp.isoformat(),
            'image_url': self.image_url,
            'total_cost': self.total_cost,
        }


@dataclass
class PriceOpportunity:
    """Represents a buy/sell opportunity with profit margin."""
    search_query: str
    buy_listing: PriceListing
    sell_listing: PriceListing
    profit_margin: float
    profit_percentage: float
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
        # Calculate profit metrics
        self.profit_margin = self.sell_listing.price - self.buy_listing.total_cost
        if self.buy_listing.total_cost > 0:
            self.profit_percentage = (self.profit_margin / self.buy_listing.total_cost) * 100
        else:
            self.profit_percentage = 0.0
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return {
            'search_query': self.search_query,
            'buy_listing': self.buy_listing.to_dict(),
            'sell_listing': self.sell_listing.to_dict(),
            'profit_margin': self.profit_margin,
            'profit_percentage': self.profit_percentage,
            'timestamp': self.timestamp.isoformat(),
        }


@dataclass
class SearchResults:
    """Results from a search query."""
    query: str
    buy_listings: List[PriceListing]
    sell_listings: List[PriceListing]
    opportunities: List[PriceOpportunity]
    timestamp: datetime = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
    
    @property
    def best_buy_price(self) -> Optional[PriceListing]:
        """Get the lowest buy price."""
        if not self.buy_listings:
            return None
        return min(self.buy_listings, key=lambda x: x.total_cost)
    
    @property
    def best_sell_price(self) -> Optional[PriceListing]:
        """Get the highest sell price."""
        if not self.sell_listings:
            return None
        return max(self.sell_listings, key=lambda x: x.price)
    
    @property
    def best_opportunity(self) -> Optional[PriceOpportunity]:
        """Get the best profit opportunity."""
        if not self.opportunities:
            return None
        return max(self.opportunities, key=lambda x: x.profit_margin)
