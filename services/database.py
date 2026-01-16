"""
Database Service
Supabase integration for persistent storage
"""
import os
from typing import Optional, List, Dict
from dotenv import load_dotenv

load_dotenv()

# Check if Supabase is configured
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')

# Supabase client (initialized lazily)
_supabase_client = None


def get_supabase_client():
    """Get or create Supabase client"""
    global _supabase_client

    if _supabase_client is None:
        if not SUPABASE_URL or not SUPABASE_KEY:
            return None

        try:
            from supabase import create_client
            _supabase_client = create_client(SUPABASE_URL, SUPABASE_KEY)
        except Exception as e:
            print(f"Error connecting to Supabase: {e}")
            return None

    return _supabase_client


def is_database_configured() -> bool:
    """Check if database is configured"""
    return bool(SUPABASE_URL and SUPABASE_KEY)


# ============ Watchlist Operations ============

def save_watchlist(user_id: str, symbols: List[str]) -> bool:
    """Save user's watchlist to database"""
    client = get_supabase_client()
    if not client:
        return False

    try:
        # Delete existing watchlist
        client.table('watchlist').delete().eq('user_id', user_id).execute()

        # Insert new watchlist items
        for symbol in symbols:
            asset_type = 'crypto' if '-USD' in symbol else 'stock'
            client.table('watchlist').insert({
                'user_id': user_id,
                'symbol': symbol,
                'asset_type': asset_type
            }).execute()

        return True
    except Exception as e:
        print(f"Error saving watchlist: {e}")
        return False


def load_watchlist(user_id: str) -> List[str]:
    """Load user's watchlist from database"""
    client = get_supabase_client()
    if not client:
        return []

    try:
        result = client.table('watchlist').select('symbol').eq('user_id', user_id).execute()
        return [row['symbol'] for row in result.data]
    except Exception as e:
        print(f"Error loading watchlist: {e}")
        return []


# ============ Portfolio Operations ============

def save_holdings(user_id: str, holdings: List[Dict]) -> bool:
    """Save user's portfolio holdings to database"""
    client = get_supabase_client()
    if not client:
        return False

    try:
        # Delete existing holdings
        client.table('holdings').delete().eq('user_id', user_id).execute()

        # Insert new holdings
        for holding in holdings:
            asset_type = 'crypto' if '-USD' in holding['symbol'] else 'stock'
            client.table('holdings').insert({
                'user_id': user_id,
                'symbol': holding['symbol'],
                'asset_type': asset_type,
                'quantity': holding['quantity'],
                'avg_cost': holding['avg_cost']
            }).execute()

        return True
    except Exception as e:
        print(f"Error saving holdings: {e}")
        return False


def load_holdings(user_id: str) -> List[Dict]:
    """Load user's portfolio holdings from database"""
    client = get_supabase_client()
    if not client:
        return []

    try:
        result = client.table('holdings').select('*').eq('user_id', user_id).execute()
        return [
            {
                'symbol': row['symbol'],
                'quantity': float(row['quantity']),
                'avg_cost': float(row['avg_cost'])
            }
            for row in result.data
        ]
    except Exception as e:
        print(f"Error loading holdings: {e}")
        return []


# ============ Paper Trading Operations ============

def save_paper_account(user_id: str, account: Dict) -> bool:
    """Save paper trading account to database"""
    client = get_supabase_client()
    if not client:
        return False

    try:
        # Upsert account
        client.table('paper_account').upsert({
            'user_id': user_id,
            'cash_balance': account['cash']
        }).execute()

        # Save paper trades
        for trade in account.get('trades', []):
            client.table('paper_trades').insert({
                'user_id': user_id,
                'symbol': trade['symbol'],
                'asset_type': 'crypto' if '-USD' in trade['symbol'] else 'stock',
                'action': trade['action'].lower(),
                'quantity': trade['quantity'],
                'price': trade['price']
            }).execute()

        return True
    except Exception as e:
        print(f"Error saving paper account: {e}")
        return False


def load_paper_account(user_id: str) -> Optional[Dict]:
    """Load paper trading account from database"""
    client = get_supabase_client()
    if not client:
        return None

    try:
        # Load account balance
        account_result = client.table('paper_account').select('*').eq('user_id', user_id).single().execute()

        # Load trades
        trades_result = client.table('paper_trades').select('*').eq('user_id', user_id).order('executed_at').execute()

        if account_result.data:
            return {
                'cash': float(account_result.data['cash_balance']),
                'trades': [
                    {
                        'symbol': t['symbol'],
                        'action': t['action'].upper(),
                        'quantity': float(t['quantity']),
                        'price': float(t['price']),
                        'timestamp': t['executed_at']
                    }
                    for t in trades_result.data
                ]
            }
        return None
    except Exception as e:
        print(f"Error loading paper account: {e}")
        return None


# ============ Learning Progress Operations ============

def save_learning_progress(user_id: str, topic: str, completed: bool) -> bool:
    """Save learning progress to database"""
    client = get_supabase_client()
    if not client:
        return False

    try:
        client.table('learning_progress').upsert({
            'user_id': user_id,
            'topic': topic,
            'completed': completed,
            'completed_at': 'now()' if completed else None
        }).execute()
        return True
    except Exception as e:
        print(f"Error saving learning progress: {e}")
        return False


def load_learning_progress(user_id: str) -> Dict[str, bool]:
    """Load learning progress from database"""
    client = get_supabase_client()
    if not client:
        return {}

    try:
        result = client.table('learning_progress').select('topic, completed').eq('user_id', user_id).execute()
        return {row['topic']: row['completed'] for row in result.data}
    except Exception as e:
        print(f"Error loading learning progress: {e}")
        return {}


# ============ Setup Instructions ============

SETUP_SQL = """
-- Run this SQL in your Supabase SQL Editor to create the required tables

-- Watchlist table
CREATE TABLE IF NOT EXISTS watchlist (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  symbol VARCHAR(10) NOT NULL,
  asset_type VARCHAR(10) CHECK (asset_type IN ('stock', 'crypto')),
  added_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(user_id, symbol)
);

-- Portfolio Holdings table
CREATE TABLE IF NOT EXISTS holdings (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  symbol VARCHAR(10) NOT NULL,
  asset_type VARCHAR(10),
  quantity DECIMAL NOT NULL,
  avg_cost DECIMAL NOT NULL,
  created_at TIMESTAMP DEFAULT NOW(),
  UNIQUE(user_id, symbol)
);

-- Paper Trading Account table
CREATE TABLE IF NOT EXISTS paper_account (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL UNIQUE,
  cash_balance DECIMAL DEFAULT 10000,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Paper Trades table
CREATE TABLE IF NOT EXISTS paper_trades (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  symbol VARCHAR(10) NOT NULL,
  asset_type VARCHAR(10),
  action VARCHAR(4) CHECK (action IN ('buy', 'sell')),
  quantity DECIMAL NOT NULL,
  price DECIMAL NOT NULL,
  executed_at TIMESTAMP DEFAULT NOW()
);

-- Learning Progress table
CREATE TABLE IF NOT EXISTS learning_progress (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  topic VARCHAR(100) NOT NULL,
  completed BOOLEAN DEFAULT FALSE,
  completed_at TIMESTAMP,
  UNIQUE(user_id, topic)
);

-- Create indexes for faster queries
CREATE INDEX IF NOT EXISTS idx_watchlist_user ON watchlist(user_id);
CREATE INDEX IF NOT EXISTS idx_holdings_user ON holdings(user_id);
CREATE INDEX IF NOT EXISTS idx_paper_trades_user ON paper_trades(user_id);
CREATE INDEX IF NOT EXISTS idx_learning_user ON learning_progress(user_id);
"""


def get_setup_sql() -> str:
    """Return SQL for setting up database tables"""
    return SETUP_SQL
