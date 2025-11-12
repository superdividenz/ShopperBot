# ShopperBot 🤖🛒

An AI-powered shopping bot that searches multiple platforms to find the best prices for buying and selling items, helping you identify profitable arbitrage opportunities.

## Features

- 🔍 **Multi-Platform Search**: Searches Amazon, eBay, Walmart, and more
- 💰 **Buy & Sell Analysis**: Finds best buy prices and current sell prices
- 📊 **Profit Opportunities**: Identifies arbitrage opportunities with profit calculations
- 🎯 **Smart Filtering**: Customizable minimum profit margins
- 📁 **Export Results**: Save search results as JSON for later analysis
- 🎨 **Beautiful CLI**: Rich terminal interface with tables and colors

## Installation

1. Clone the repository:
```bash
git clone https://github.com/superdividenz/ShopperBot.git
cd ShopperBot
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. (Optional) Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys if you have them
```

## Usage

### Basic Search

Search for an item and see buy/sell opportunities:

```bash
python cli.py search "iPhone 14 Pro"
```

### Advanced Options

```bash
# Limit results per platform
python cli.py search "Nintendo Switch" --max-results 20

# Export results to JSON
python cli.py search "iPad Air" --export

# Set minimum profit margin
python cli.py search "PS5" --min-profit 50
```

### Buy-Only Search

Find the best prices to buy an item:

```bash
python cli.py buy "AirPods Pro"
```

### Sell-Only Search

Check current sell prices:

```bash
python cli.py sell "MacBook Pro"
```

### List Platforms

See all available platforms:

```bash
python cli.py platforms
```

## How It Works

1. **Search**: Enter a product name or keywords
2. **Scraping**: The bot searches multiple platforms for listings
3. **Analysis**: Compares buy prices vs. sell prices
4. **Results**: Shows profitable opportunities ranked by profit margin

## Example Output

```
📊 RESULTS FOR: iPhone 14 Pro
================================================================

📈 Summary:
  • Buy listings found: 25
  • Sell listings found: 18
  • Opportunities found: 12

💵 Best Buy Price: $899.00
  Platform: Amazon
  Title: Apple iPhone 14 Pro 128GB - Space Black

💰 Best Sell Price: $1,049.00
  Platform: eBay
  Title: iPhone 14 Pro 128GB Space Black - Like New

🎯 TOP OPPORTUNITIES:

#1 - Profit: $150.00 (16.7%)
  BUY:  $899.00 on Amazon
        Apple iPhone 14 Pro 128GB - Space Black
  SELL: $1,049.00 on eBay
        iPhone 14 Pro 128GB Space Black - Like New
```

## Configuration

Edit the `.env` file to customize:

- `MAX_RESULTS_PER_PLATFORM`: Number of results per platform (default: 10)
- `MIN_PROFIT_MARGIN`: Minimum profit to show opportunities (default: 10)
- `CACHE_DURATION_HOURS`: How long to cache results (default: 24)

## Supported Platforms

### Buying
- ✅ Amazon
- ✅ eBay
- ✅ Walmart
- 🚧 Target (coming soon)

### Selling
- ✅ eBay (sold listings)
- 🚧 Facebook Marketplace (coming soon)
- 🚧 Mercari (coming soon)
- 🚧 Craigslist (coming soon)

## Important Notes

⚠️ **Web Scraping Disclaimer**: This tool scrapes public data from e-commerce websites. Please:
- Use responsibly and respect rate limits
- Check each platform's Terms of Service
- Consider using official APIs where available
- Don't use for commercial purposes without permission

⚠️ **Price Accuracy**: Prices are snapshots and may change. Always verify current prices before making purchases.

⚠️ **Not Financial Advice**: This tool is for informational purposes only. Do your own research before buying/selling.

## Troubleshooting

### No results found
- Try different search terms
- Some platforms may block scrapers - consider using VPN
- Check your internet connection

### Import errors
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Activate your virtual environment

### Rate limiting
- Add delays between searches
- Use the cache feature to avoid repeated searches

## Development

### Project Structure
```
ShopperBot/
├── cli.py                  # Command-line interface
├── shopperbot.py          # Main bot engine
├── models.py              # Data models
├── config.py              # Configuration
├── scrapers/              # Platform scrapers
│   ├── base_scraper.py
│   ├── ebay_scraper.py
│   ├── amazon_scraper.py
│   └── walmart_scraper.py
└── requirements.txt       # Dependencies
```

### Adding New Platforms

1. Create a new scraper in `scrapers/`
2. Extend `BaseScraper` class
3. Implement `search_buy()` and `search_sell()` methods
4. Register in `ScraperManager`

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - feel free to use for personal projects!

## Roadmap

- [ ] Add more platforms (Target, Best Buy, Newegg)
- [ ] Implement Selenium for dynamic sites
- [ ] Add price history tracking
- [ ] Create web dashboard
- [ ] Add email/SMS alerts for opportunities
- [ ] Machine learning for price prediction
- [ ] Mobile app

## Support

Found a bug? Have a feature request? Open an issue on GitHub!

---

Made with ❤️ by ShopperBot Team
