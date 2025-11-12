#!/usr/bin/env python3
"""
Example usage of ShopperBot.

This script demonstrates how to use the bot programmatically.
"""

from shopperbot import ShopperBot


def main():
    """Run example searches."""
    # Create bot instance
    bot = ShopperBot()
    
    # Example 1: Search for a product
    print("\n" + "="*60)
    print("EXAMPLE 1: Searching for 'Nintendo Switch'")
    print("="*60)
    
    results = bot.search("Nintendo Switch", max_results=5)
    bot.display_results(results)
    
    # Example 2: Export results
    print("\n" + "="*60)
    print("EXAMPLE 2: Exporting results to JSON")
    print("="*60)
    
    results2 = bot.search("AirPods Pro", max_results=5)
    bot.export_results(results2, "airpods_results.json")
    
    # Example 3: Access specific data
    print("\n" + "="*60)
    print("EXAMPLE 3: Accessing specific data")
    print("="*60)
    
    if results.best_buy_price:
        print(f"\nBest place to buy: {results.best_buy_price.platform.value}")
        print(f"Price: ${results.best_buy_price.total_cost:.2f}")
        print(f"URL: {results.best_buy_price.url}")
    
    if results.best_opportunity:
        opp = results.best_opportunity
        print(f"\n🎯 Best Opportunity:")
        print(f"   Buy for: ${opp.buy_listing.total_cost:.2f}")
        print(f"   Sell for: ${opp.sell_listing.price:.2f}")
        print(f"   Profit: ${opp.profit_margin:.2f} ({opp.profit_percentage:.1f}%)")


if __name__ == "__main__":
    main()
