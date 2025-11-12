#!/bin/bash

# ShopperBot Setup and Quick Test Script
# This script helps you get started with ShopperBot

echo "🤖 ShopperBot - Setup & Quick Test"
echo "===================================="
echo ""

# Check if we're in the right directory
if [ ! -f "shopperbot.py" ]; then
    echo "❌ Error: Please run this script from the ShopperBot directory"
    exit 1
fi

echo "✓ Found ShopperBot directory"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment exists"
fi
echo ""

# Activate virtual environment and install dependencies
echo "📥 Installing dependencies..."
source .venv/bin/activate
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "⚙️  Creating .env configuration file..."
    cp .env.example .env
    echo "✓ Configuration file created (.env)"
else
    echo "✓ Configuration file exists"
fi
echo ""

# Run quick test
echo "🧪 Running quick test..."
echo ""
python test_bot.py

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Quick Start Commands:"
echo "====================="
echo ""
echo "1. Search for products:"
echo "   python cli.py search \"iPhone 14\""
echo ""
echo "2. Start web interface:"
echo "   python web_app.py"
echo "   Then open: http://localhost:5000"
echo ""
echo "3. Run examples:"
echo "   python example.py"
echo ""
echo "📖 For more help, see:"
echo "   - QUICKSTART.md (5-minute guide)"
echo "   - README.md (full documentation)"
echo "   - PROJECT_SUMMARY.md (feature overview)"
echo ""
echo "Happy shopping! 🛒✨"
