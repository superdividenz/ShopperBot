# ShopperBot Quick Start Guide 🚀

## What is ShopperBot?

ShopperBot is an AI-powered shopping assistant that automatically searches multiple online marketplaces (Amazon, eBay, Walmart) to:

1. **Find the lowest buy prices** for products
2. **Find the highest sell prices** for those same products
3. **Calculate profit opportunities** by comparing buy vs. sell prices

Perfect for resellers, arbitrage enthusiasts, or anyone looking for the best deals!

## 5-Minute Quick Start

### 1. Install Dependencies

```bash
# Make sure you're in the ShopperBot directory
cd /Users/patrick/Documents/GitHub/ShopperBot

# Dependencies are already installed in your virtual environment!
# If needed: pip install -r requirements.txt
```

### 2. Run Your First Search

**Option A: Use the CLI (Recommended)**

```bash
python cli.py search "iPhone 14"
```

**Option B: Run the test script**

```bash
python test_bot.py
```

**Option C: Run the example script**

```bash
python example.py
```

### 3. Understand the Results

The bot will show you:

```
📊 Summary:
  • Buy listings found: 25      ← Products available to buy
  • Sell listings found: 18     ← Products recently sold
  • Opportunities found: 12     ← Profitable buy/sell combos

💵 Best Buy Price: $899.00     ← Cheapest place to buy
  Platform: Amazon

💰 Best Sell Price: $1,049.00  ← Highest recent sale price
  Platform: eBay

🎯 TOP OPPORTUNITIES:
#1 - Profit: $150.00 (16.7%)   ← Potential profit!
```

## Common Use Cases

### Find the Best Deal to Buy Something

```bash
python cli.py buy "Nintendo Switch"
```

### Check What Items Are Selling For

```bash
python cli.py sell "MacBook Pro"
```

### Find Arbitrage Opportunities

```bash
python cli.py search "AirPods Pro" --min-profit 30
```

This shows only opportunities with at least $30 profit.

### Export Results for Later

```bash
python cli.py search "PS5" --export
```

Saves results to a JSON file you can analyze later.

## CLI Commands Cheat Sheet

```bash
# Basic search
python cli.py search "PRODUCT_NAME"

# Limit results
python cli.py search "PRODUCT_NAME" --max-results 20

# Set minimum profit
python cli.py search "PRODUCT_NAME" --min-profit 50

# Export to JSON
python cli.py search "PRODUCT_NAME" --export

# Buy-only search
python cli.py buy "PRODUCT_NAME"

# Sell-only search  
python cli.py sell "PRODUCT_NAME"

# List platforms
python cli.py platforms
```

## Tips for Best Results

### 1. Use Specific Product Names
✅ Good: "iPhone 14 Pro 128GB"
❌ Bad: "phone"

### 2. Try Different Variations
- "Nintendo Switch OLED"
- "Nintendo Switch Console"
- "Switch OLED"

### 3. Realistic Profit Expectations
- Small items: Look for 20-50% profit margins
- Expensive items: Even 5-10% can be significant
- Consider fees, shipping, taxes in real scenarios

### 4. Verify Prices
- Always double-check current prices on the actual websites
- Prices change frequently
- Some listings may be outdated

## Understanding Profit Opportunities

When the bot shows an opportunity:

```
#1 - Profit: $150.00 (16.7%)
  BUY:  $899.00 on Amazon
  SELL: $1,049.00 on eBay
```

This means:
- You could buy it on Amazon for $899
- Recent eBay sales were $1,049
- Theoretical profit: $150 (16.7% return)

**Remember:**
- This doesn't include selling fees (eBay charges ~10-13%)
- Doesn't include shipping costs
- Doesn't guarantee you'll sell at that price
- Always do your own research!

## Troubleshooting

### "No listings found"
- Try different search terms
- Some products may not be available
- Try a more popular item like "iPhone" or "AirPods"

### Script not running
```bash
# Make sure you're using the right Python
/Users/patrick/Documents/GitHub/ShopperBot/.venv/bin/python cli.py search "iPhone"
```

### Slow performance
- Reduce max results: `--max-results 5`
- Some platforms take longer to scrape
- Normal for first search (no cache)

## Next Steps

1. **Try different products** - See what opportunities exist
2. **Experiment with options** - Try different max-results and min-profit values
3. **Export results** - Build a database of opportunities
4. **Customize** - Edit `config.py` to change defaults

## Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Look at [example.py](example.py) for code examples
- Run [test_bot.py](test_bot.py) to verify everything works

## Important Disclaimer

⚠️ **This tool is for educational and research purposes**

- Always verify prices before making purchases
- Respect website Terms of Service
- Consider fees, taxes, and shipping in calculations
- Not financial advice - do your own research
- Actual profits may differ significantly from estimates

---

Happy shopping! 🛒✨
