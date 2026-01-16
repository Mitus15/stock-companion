"""
Database Service
Connects to Cloudflare Worker API for D1 database access
"""
import os
import requests
from typing import Optional, List, Dict
from dotenv import load_dotenv

load_dotenv()

# Worker API configuration
WORKER_URL = os.getenv('WORKER_URL', 'https://stock-companion-api.maniodubo.workers.dev')
API_KEY = os.getenv('WORKER_API_KEY', '')


def _headers():
    """Get request headers with auth"""
    headers = {'Content-Type': 'application/json'}
    if API_KEY:
        headers['Authorization'] = f'Bearer {API_KEY}'
    return headers


def _get(endpoint: str) -> Optional[Dict]:
    """Make GET request to Worker API"""
    try:
        response = requests.get(f"{WORKER_URL}{endpoint}", headers=_headers(), timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"API GET error: {e}")
        return None


def _post(endpoint: str, data: Dict = None) -> bool:
    """Make POST request to Worker API"""
    try:
        response = requests.post(
            f"{WORKER_URL}{endpoint}",
            headers=_headers(),
            json=data or {},
            timeout=10
        )
        response.raise_for_status()
        return response.json().get('success', True)
    except Exception as e:
        print(f"API POST error: {e}")
        return False


def _delete(endpoint: str) -> bool:
    """Make DELETE request to Worker API"""
    try:
        response = requests.delete(f"{WORKER_URL}{endpoint}", headers=_headers(), timeout=10)
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"API DELETE error: {e}")
        return False


def is_database_configured() -> bool:
    """Check if database connection works"""
    result = _get('/health')
    return result is not None and result.get('status') == 'ok'


# ============ Watchlist Operations ============

def get_watchlist() -> List[str]:
    """Get all watchlist symbols"""
    result = _get('/watchlist')
    if result and 'data' in result:
        return [row['symbol'] for row in result['data']]
    return []


def add_to_watchlist(symbol: str, asset_type: str = 'stock') -> bool:
    """Add symbol to watchlist"""
    return _post('/watchlist', {'symbol': symbol, 'asset_type': asset_type})


def remove_from_watchlist(symbol: str) -> bool:
    """Remove symbol from watchlist"""
    return _delete(f'/watchlist/{symbol}')


# ============ Portfolio Operations ============

def get_holdings() -> List[Dict]:
    """Get all portfolio holdings"""
    result = _get('/holdings')
    if result and 'data' in result:
        return [
            {
                'symbol': row['symbol'],
                'quantity': float(row['quantity']),
                'avg_cost': float(row['avg_cost']),
                'asset_type': row.get('asset_type', 'stock')
            }
            for row in result['data']
        ]
    return []


def upsert_holding(symbol: str, quantity: float, avg_cost: float, asset_type: str = 'stock') -> bool:
    """Add or update a holding"""
    return _post('/holdings', {
        'symbol': symbol,
        'quantity': quantity,
        'avg_cost': avg_cost,
        'asset_type': asset_type
    })


def delete_holding(symbol: str) -> bool:
    """Remove a holding"""
    return _delete(f'/holdings/{symbol}')


# ============ Paper Trading Operations ============

def get_paper_account() -> Dict:
    """Get paper trading account"""
    result = _get('/paper/account')
    if result and 'data' in result:
        return {
            'cash': float(result['data'].get('cash_balance', 10000)),
            'starting_cash': float(result['data'].get('starting_cash', 10000))
        }
    return {'cash': 10000, 'starting_cash': 10000}


def update_paper_cash(new_balance: float) -> bool:
    """Update paper account cash balance"""
    return _post('/paper/account', {'cash_balance': new_balance})


def reset_paper_account() -> bool:
    """Reset paper trading account"""
    return _post('/paper/reset')


def add_paper_trade(symbol: str, action: str, quantity: float, price: float, asset_type: str = 'stock') -> bool:
    """Record a paper trade"""
    return _post('/paper/trades', {
        'symbol': symbol,
        'action': action,
        'quantity': quantity,
        'price': price,
        'asset_type': asset_type
    })


def get_paper_trades(limit: int = 50) -> List[Dict]:
    """Get paper trade history"""
    result = _get(f'/paper/trades?limit={limit}')
    if result and 'data' in result:
        return result['data']
    return []


def get_paper_positions() -> Dict[str, Dict]:
    """Get current paper positions"""
    result = _get('/paper/positions')
    if result and 'data' in result:
        return result['data']
    return {}


# ============ Learning Progress ============

def get_learning_progress() -> Dict[str, bool]:
    """Get learning progress"""
    result = _get('/learning')
    if result and 'data' in result:
        return result['data']
    return {}


def mark_topic_complete(topic: str) -> bool:
    """Mark a learning topic as complete"""
    return _post('/learning', {'topic': topic})
