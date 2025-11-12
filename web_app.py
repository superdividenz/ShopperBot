"""
Simple web interface for ShopperBot using Flask.

Run with: python web_app.py
Then open: http://localhost:5000
"""

from flask import Flask, render_template, request, jsonify
from shopperbot import ShopperBot
import json

app = Flask(__name__)
bot = ShopperBot()


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/search', methods=['POST'])
def search():
    """Handle search requests."""
    data = request.get_json()
    query = data.get('query', '')
    max_results = data.get('max_results', 10)
    
    if not query:
        return jsonify({'error': 'No query provided'}), 400
    
    try:
        # Perform search
        results = bot.search(query, max_results)
        
        # Convert to dict
        response = {
            'query': results.query,
            'timestamp': results.timestamp.isoformat(),
            'summary': {
                'buy_listings': len(results.buy_listings),
                'sell_listings': len(results.sell_listings),
                'opportunities': len(results.opportunities),
            },
            'best_buy': results.best_buy_price.to_dict() if results.best_buy_price else None,
            'best_sell': results.best_sell_price.to_dict() if results.best_sell_price else None,
            'opportunities': [opp.to_dict() for opp in results.opportunities[:10]],
            'buy_listings': [listing.to_dict() for listing in sorted(results.buy_listings, key=lambda x: x.total_cost)[:20]],
            'sell_listings': [listing.to_dict() for listing in sorted(results.sell_listings, key=lambda x: x.price, reverse=True)[:20]],
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    print("🚀 Starting ShopperBot Web Interface...")
    print("📱 Open your browser to: http://localhost:5000")
    app.run(debug=True, port=5000)
