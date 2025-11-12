"""Main ShopperBot engine."""
from typing import List, Optional
from datetime import datetime
import json

from models import SearchResults, PriceListing, PriceOpportunity, ListingType
from scrapers import ScraperManager
from config import MIN_PROFIT_MARGIN, MAX_RESULTS_PER_PLATFORM


class ShopperBot:
    """Main bot for finding buy/sell opportunities."""
    
    def __init__(self):
        self.scraper_manager = ScraperManager()
    
    def search(self, query: str, max_results: int = MAX_RESULTS_PER_PLATFORM) -> SearchResults:
        """
        Search for items across all platforms and analyze opportunities.
        
        Args:
            query: The search query (e.g., "iPhone 14 Pro")
            max_results: Maximum results per platform
            
        Returns:
            SearchResults object with buy/sell listings and opportunities
        """
        print(f"\n🔍 Searching for: {query}")
        print("=" * 60)
        
        buy_listings = []
        sell_listings = []
        
        # Search buying platforms
        print("\n📦 Searching buying platforms...")
        for scraper in self.scraper_manager.get_all_scrapers():
            try:
                print(f"  • {scraper.platform.value.title()}...", end=" ")
                listings = scraper.search_buy(query, max_results)
                buy_listings.extend(listings)
                print(f"✓ Found {len(listings)} listings")
            except Exception as e:
                print(f"✗ Error: {e}")
        
        # Search selling platforms (mainly eBay for now)
        print("\n💰 Searching selling platforms...")
        ebay_scraper = self.scraper_manager.get_scraper('ebay')
        if ebay_scraper:
            try:
                print(f"  • eBay (sold listings)...", end=" ")
                listings = ebay_scraper.search_sell(query, max_results)
                sell_listings.extend(listings)
                print(f"✓ Found {len(listings)} listings")
            except Exception as e:
                print(f"✗ Error: {e}")
        
        # Analyze opportunities
        opportunities = self._analyze_opportunities(query, buy_listings, sell_listings)
        
        return SearchResults(
            query=query,
            buy_listings=buy_listings,
            sell_listings=sell_listings,
            opportunities=opportunities
        )
    
    def _analyze_opportunities(
        self, 
        query: str,
        buy_listings: List[PriceListing], 
        sell_listings: List[PriceListing]
    ) -> List[PriceOpportunity]:
        """Analyze buy and sell listings to find profitable opportunities."""
        opportunities = []
        
        if not buy_listings or not sell_listings:
            return opportunities
        
        # Sort listings
        buy_listings_sorted = sorted(buy_listings, key=lambda x: x.total_cost)
        sell_listings_sorted = sorted(sell_listings, key=lambda x: x.price, reverse=True)
        
        # Match best buy with best sell prices
        for buy in buy_listings_sorted[:10]:  # Top 10 cheapest to buy
            for sell in sell_listings_sorted[:10]:  # Top 10 most expensive to sell
                profit = sell.price - buy.total_cost
                
                if profit > MIN_PROFIT_MARGIN:
                    opportunity = PriceOpportunity(
                        search_query=query,
                        buy_listing=buy,
                        sell_listing=sell,
                        profit_margin=profit,
                        profit_percentage=0.0  # Will be calculated in __post_init__
                    )
                    opportunities.append(opportunity)
        
        # Sort by profit margin
        opportunities.sort(key=lambda x: x.profit_margin, reverse=True)
        
        return opportunities
    
    def display_results(self, results: SearchResults):
        """Display search results in a readable format."""
        print("\n" + "=" * 60)
        print(f"📊 RESULTS FOR: {results.query}")
        print("=" * 60)
        
        # Summary
        print(f"\n📈 Summary:")
        print(f"  • Buy listings found: {len(results.buy_listings)}")
        print(f"  • Sell listings found: {len(results.sell_listings)}")
        print(f"  • Opportunities found: {len(results.opportunities)}")
        
        # Best buy price
        if results.best_buy_price:
            listing = results.best_buy_price
            print(f"\n💵 Best Buy Price: ${listing.total_cost:.2f}")
            print(f"  Platform: {listing.platform.value.title()}")
            print(f"  Title: {listing.title[:60]}...")
            print(f"  URL: {listing.url}")
        
        # Best sell price
        if results.best_sell_price:
            listing = results.best_sell_price
            print(f"\n💰 Best Sell Price: ${listing.price:.2f}")
            print(f"  Platform: {listing.platform.value.title()}")
            print(f"  Title: {listing.title[:60]}...")
            print(f"  URL: {listing.url}")
        
        # Top opportunities
        if results.opportunities:
            print(f"\n🎯 TOP OPPORTUNITIES:")
            print("-" * 60)
            for i, opp in enumerate(results.opportunities[:5], 1):
                print(f"\n#{i} - Profit: ${opp.profit_margin:.2f} ({opp.profit_percentage:.1f}%)")
                print(f"  BUY:  ${opp.buy_listing.total_cost:.2f} on {opp.buy_listing.platform.value.title()}")
                print(f"        {opp.buy_listing.title[:50]}...")
                print(f"  SELL: ${opp.sell_listing.price:.2f} on {opp.sell_listing.platform.value.title()}")
                print(f"        {opp.sell_listing.title[:50]}...")
        else:
            print(f"\n⚠️  No profitable opportunities found with minimum margin of ${MIN_PROFIT_MARGIN}")
    
    def export_results(self, results: SearchResults, filename: Optional[str] = None):
        """Export results to JSON file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"results_{results.query.replace(' ', '_')}_{timestamp}.json"
        
        data = {
            'query': results.query,
            'timestamp': results.timestamp.isoformat(),
            'buy_listings': [listing.to_dict() for listing in results.buy_listings],
            'sell_listings': [listing.to_dict() for listing in results.sell_listings],
            'opportunities': [opp.to_dict() for opp in results.opportunities],
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"\n✅ Results exported to: {filename}")
