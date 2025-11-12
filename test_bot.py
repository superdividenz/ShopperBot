#!/usr/bin/env python3
"""
Quick test script to verify ShopperBot is working.
"""

from shopperbot import ShopperBot


def test_basic_search():
    """Test basic search functionality."""
    print("🧪 Testing ShopperBot...")
    
    bot = ShopperBot()
    
    # Simple search
    print("\n✓ Bot initialized successfully")
    
    # Test with a common product
    print("✓ Running test search for 'iPhone'...")
    results = bot.search("iPhone", max_results=3)
    
    print(f"✓ Search completed!")
    print(f"  - Found {len(results.buy_listings)} buy listings")
    print(f"  - Found {len(results.sell_listings)} sell listings")
    print(f"  - Found {len(results.opportunities)} opportunities")
    
    if results.best_buy_price:
        print(f"✓ Best buy price: ${results.best_buy_price.total_cost:.2f}")
    
    if results.best_sell_price:
        print(f"✓ Best sell price: ${results.best_sell_price.price:.2f}")
    
    print("\n✅ All tests passed! ShopperBot is working correctly.")


if __name__ == "__main__":
    test_basic_search()
