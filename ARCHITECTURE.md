# ShopperBot Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACES                       │
├─────────────────────────────────────────────────────────────┤
│  CLI (cli.py)     │  Web App (web_app.py)  │  Python API   │
│  Rich Terminal    │  Flask + HTML/CSS/JS   │  Direct Usage │
└──────────┬────────┴────────────┬────────────┴───────────┬───┘
           │                     │                        │
           └─────────────────────┼────────────────────────┘
                                 ▼
                    ┌────────────────────────┐
                    │   ShopperBot Engine    │
                    │    (shopperbot.py)     │
                    └────────────┬───────────┘
                                 │
                    ┌────────────┴───────────┐
                    │  Scraper Manager       │
                    │  (scrapers/__init__.py)│
                    └────────────┬───────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        │                        │                        │
        ▼                        ▼                        ▼
┌───────────────┐      ┌───────────────┐      ┌───────────────┐
│ Amazon        │      │ eBay          │      │ Walmart       │
│ Scraper       │      │ Scraper       │      │ Scraper       │
├───────────────┤      ├───────────────┤      ├───────────────┤
│ • Buy prices  │      │ • Buy prices  │      │ • Buy prices  │
│ • Ratings     │      │ • Sell prices │      │               │
│ • Images      │      │ • Conditions  │      │               │
└───────┬───────┘      └───────┬───────┘      └───────┬───────┘
        │                      │                      │
        └──────────────────────┼──────────────────────┘
                               │
                               ▼
                    ┌────────────────────────┐
                    │   Data Models          │
                    │   (models.py)          │
                    ├────────────────────────┤
                    │ • PriceListing         │
                    │ • PriceOpportunity     │
                    │ • SearchResults        │
                    └────────────┬───────────┘
                                 │
                    ┌────────────┴───────────┐
                    │                        │
                    ▼                        ▼
          ┌──────────────────┐    ┌──────────────────┐
          │ Analysis Engine  │    │ Export System    │
          ├──────────────────┤    ├──────────────────┤
          │ • Price Compare  │    │ • JSON Export    │
          │ • Profit Calc    │    │ • Data Storage   │
          │ • Ranking        │    │ • Cache          │
          └──────────────────┘    └──────────────────┘
```

## Data Flow

### 1. Search Request
```
User Input: "iPhone 14 Pro"
     │
     ├─> ShopperBot.search()
     │
     ├─> ScraperManager.get_all_scrapers()
     │
     └─> Parallel scraping across platforms
```

### 2. Data Collection
```
Amazon Scraper          eBay Scraper           Walmart Scraper
      │                       │                       │
      ├─> HTTP Request        ├─> HTTP Request       ├─> HTTP Request
      ├─> Parse HTML          ├─> Parse HTML         ├─> Parse HTML
      ├─> Extract Prices      ├─> Extract Prices     ├─> Extract Prices
      │                       │                       │
      └───────────────────────┴───────────────────────┘
                              │
                              ▼
                    List[PriceListing]
```

### 3. Analysis
```
Buy Listings (28)               Sell Listings (15)
      │                                │
      ├─> Sort by total cost           ├─> Sort by price (desc)
      │                                │
      └────────────┬───────────────────┘
                   │
                   ▼
          Match & Calculate Profit
                   │
                   ├─> For each buy listing
                   ├─> Compare with sell listings
                   ├─> Calculate profit margin
                   └─> Filter by MIN_PROFIT_MARGIN
                   │
                   ▼
          List[PriceOpportunity]
```

### 4. Results
```
SearchResults
├─> buy_listings: List[PriceListing]
├─> sell_listings: List[PriceListing]
├─> opportunities: List[PriceOpportunity]
├─> best_buy_price: PriceListing
├─> best_sell_price: PriceListing
└─> best_opportunity: PriceOpportunity
```

## Component Details

### Models (models.py)
```python
PriceListing
├─ platform: Platform (enum)
├─ listing_type: ListingType (buy/sell)
├─ title: str
├─ price: float
├─ url: str
├─ condition: str
├─ shipping_cost: float
└─ total_cost: float (computed)

PriceOpportunity
├─ search_query: str
├─ buy_listing: PriceListing
├─ sell_listing: PriceListing
├─ profit_margin: float (computed)
└─ profit_percentage: float (computed)

SearchResults
├─ query: str
├─ buy_listings: List[PriceListing]
├─ sell_listings: List[PriceListing]
├─ opportunities: List[PriceOpportunity]
├─ best_buy_price: PriceListing (computed)
├─ best_sell_price: PriceListing (computed)
└─ best_opportunity: PriceOpportunity (computed)
```

### Scrapers

#### Base Scraper (base_scraper.py)
```python
BaseScraper
├─ __init__(platform)
├─ search_buy(query, max_results) → List[PriceListing]
├─ search_sell(query, max_results) → List[PriceListing]
├─ _get_soup(url) → BeautifulSoup
├─ _parse_price(price_str) → float
└─ _random_delay()
```

#### Platform-Specific Scrapers
- **AmazonScraper**: Searches Amazon products
- **EbayScraper**: Searches eBay (current + sold listings)
- **WalmartScraper**: Searches Walmart products

### Configuration (config.py)
```python
Settings
├─ API Keys (optional)
│  ├─ EBAY_APP_ID
│  └─ AMAZON_API_KEY
├─ Bot Settings
│  ├─ MAX_RESULTS_PER_PLATFORM
│  ├─ CACHE_DURATION_HOURS
│  └─ MIN_PROFIT_MARGIN
└─ Platform Lists
   ├─ BUY_PLATFORMS
   └─ SELL_PLATFORMS
```

## API Usage Examples

### Basic Search
```python
from shopperbot import ShopperBot

bot = ShopperBot()
results = bot.search("iPhone 14", max_results=10)
```

### Access Results
```python
# Best prices
best_buy = results.best_buy_price
best_sell = results.best_sell_price

# All listings
for listing in results.buy_listings:
    print(f"{listing.platform}: ${listing.total_cost}")

# Opportunities
for opp in results.opportunities:
    print(f"Profit: ${opp.profit_margin}")
```

### Export Data
```python
bot.export_results(results, "my_search.json")
```

## CLI Commands

```bash
# Basic search
python cli.py search "QUERY"

# With options
python cli.py search "QUERY" --max-results 20 --min-profit 50 --export

# Buy/Sell only
python cli.py buy "QUERY"
python cli.py sell "QUERY"

# List platforms
python cli.py platforms
```

## Web Interface Flow

```
Browser → HTTP Request → Flask App → ShopperBot → Scrapers
   ↑                                                    ↓
   │                                              Collect Data
   │                                                    ↓
   └──────────── JSON Response ←────────── Analyze & Format
```

## Performance Considerations

### Optimization Strategies
1. **Parallel Scraping**: Multiple platforms scraped simultaneously
2. **Caching**: Results cached for CACHE_DURATION_HOURS
3. **Rate Limiting**: Random delays between requests
4. **Error Handling**: Graceful failures per platform

### Typical Response Times
- Single platform: 2-5 seconds
- Multiple platforms: 5-10 seconds (parallel)
- With caching: < 1 second

## Extension Points

### Adding New Platforms
1. Create new scraper class extending `BaseScraper`
2. Implement `search_buy()` and `search_sell()`
3. Register in `ScraperManager`

### Adding Features
- Price history tracking → Add database layer
- Email alerts → Add notification system
- ML predictions → Add model training
- Mobile app → Add REST API

## Error Handling

```
Try-Catch Hierarchy
├─ ShopperBot.search()
│  └─ Per-scraper exceptions
│     └─ Continue on individual failures
├─ CLI
│  └─ Display user-friendly errors
└─ Web App
   └─ Return JSON error responses
```

## Security Considerations

1. **Rate Limiting**: Respect website ToS
2. **User Agents**: Identify as bot
3. **Error Handling**: Don't expose internal errors
4. **API Keys**: Store in .env file (not in code)
5. **Input Validation**: Sanitize search queries

## Future Architecture

```
Current: Scraping-based
Future: API-first with scraping fallback

API Layer
├─ Official APIs (eBay, Amazon)
├─ Third-party APIs
└─ Scraping (fallback)

Database Layer
├─ Price history
├─ User accounts
└─ Watchlists

Notification System
├─ Email alerts
├─ SMS alerts
└─ Push notifications
```

---

**Last Updated**: November 11, 2025
**Version**: 1.0
