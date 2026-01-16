"""
Stock Data Service
Fetches stock and market data using yfinance
"""
import yfinance as yf
import pandas as pd
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import streamlit as st


@st.cache_data(ttl=300)  # Cache for 5 minutes
def get_stock_info(symbol: str) -> Dict:
    """
    Get comprehensive stock information

    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')

    Returns:
        Dictionary with stock info including price, metrics, and company details
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info

        return {
            'symbol': symbol.upper(),
            'name': info.get('longName', info.get('shortName', symbol)),
            'price': info.get('currentPrice', info.get('regularMarketPrice')),
            'previous_close': info.get('previousClose'),
            'open': info.get('open', info.get('regularMarketOpen')),
            'day_high': info.get('dayHigh', info.get('regularMarketDayHigh')),
            'day_low': info.get('dayLow', info.get('regularMarketDayLow')),
            'volume': info.get('volume', info.get('regularMarketVolume')),
            'avg_volume': info.get('averageVolume'),
            'market_cap': info.get('marketCap'),
            'pe_ratio': info.get('trailingPE'),
            'forward_pe': info.get('forwardPE'),
            'eps': info.get('trailingEps'),
            'dividend_yield': info.get('dividendYield'),
            'fifty_two_week_high': info.get('fiftyTwoWeekHigh'),
            'fifty_two_week_low': info.get('fiftyTwoWeekLow'),
            'fifty_day_avg': info.get('fiftyDayAverage'),
            'two_hundred_day_avg': info.get('twoHundredDayAverage'),
            'sector': info.get('sector'),
            'industry': info.get('industry'),
            'description': info.get('longBusinessSummary'),
            'website': info.get('website'),
            'change': None,  # Calculated below
            'change_pct': None,  # Calculated below
        }
    except Exception as e:
        return {'error': str(e), 'symbol': symbol}


def calculate_change(current: float, previous: float) -> tuple:
    """Calculate price change and percentage"""
    if current and previous:
        change = current - previous
        change_pct = (change / previous) * 100
        return change, change_pct
    return None, None


@st.cache_data(ttl=60)  # Cache for 1 minute
def get_stock_price(symbol: str) -> Dict:
    """
    Get current stock price with change

    Args:
        symbol: Stock ticker symbol

    Returns:
        Dictionary with price, change, and change percentage
    """
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period='2d')

        if len(hist) >= 1:
            current_price = hist['Close'].iloc[-1]
            previous_close = hist['Close'].iloc[-2] if len(hist) >= 2 else current_price

            change, change_pct = calculate_change(current_price, previous_close)

            return {
                'symbol': symbol.upper(),
                'price': round(current_price, 2),
                'change': round(change, 2) if change else 0,
                'change_pct': round(change_pct, 2) if change_pct else 0,
                'volume': int(hist['Volume'].iloc[-1]) if 'Volume' in hist else None
            }
    except Exception as e:
        return {'error': str(e), 'symbol': symbol}

    return {'symbol': symbol, 'price': None, 'error': 'No data available'}


@st.cache_data(ttl=300)
def get_stock_history(symbol: str, period: str = '1y') -> pd.DataFrame:
    """
    Get historical stock data

    Args:
        symbol: Stock ticker symbol
        period: Time period ('1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', 'max')

    Returns:
        DataFrame with OHLCV data
    """
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period=period)
        return hist
    except Exception as e:
        return pd.DataFrame()


@st.cache_data(ttl=60)
def get_market_summary() -> Dict:
    """
    Get summary of major market indices and crypto

    Returns:
        Dictionary with data for SPY, QQQ, DIA, BTC-USD, ETH-USD
    """
    symbols = ['SPY', 'QQQ', 'DIA', 'BTC-USD', 'ETH-USD']
    summary = {}

    for symbol in symbols:
        data = get_stock_price(symbol)
        if 'error' not in data:
            summary[symbol] = data

    return summary


@st.cache_data(ttl=300)
def get_top_movers(limit: int = 10) -> Dict[str, List]:
    """
    Get top gainers and losers from S&P 500

    Returns:
        Dictionary with 'gainers' and 'losers' lists
    """
    # Popular stocks to check (subset of S&P 500)
    symbols = [
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'BRK-B',
        'UNH', 'JNJ', 'V', 'XOM', 'JPM', 'PG', 'MA', 'HD', 'CVX', 'MRK',
        'ABBV', 'PFE', 'KO', 'PEP', 'COST', 'TMO', 'AVGO', 'MCD', 'WMT',
        'CSCO', 'ACN', 'ABT', 'DHR', 'VZ', 'ADBE', 'CRM', 'NKE', 'CMCSA',
        'INTC', 'AMD', 'QCOM', 'TXN', 'NFLX', 'PYPL', 'BA', 'DIS', 'IBM'
    ]

    movers = []
    for symbol in symbols:
        try:
            data = get_stock_price(symbol)
            if 'error' not in data and data.get('change_pct') is not None:
                movers.append(data)
        except:
            continue

    # Sort by change percentage
    movers.sort(key=lambda x: x.get('change_pct', 0), reverse=True)

    return {
        'gainers': movers[:limit],
        'losers': movers[-limit:][::-1]
    }


@st.cache_data(ttl=3600)
def search_stocks(query: str) -> List[Dict]:
    """
    Search for stocks by name or symbol

    Args:
        query: Search term

    Returns:
        List of matching stocks
    """
    # Common stocks database for search
    stocks_db = {
        'AAPL': 'Apple Inc.',
        'MSFT': 'Microsoft Corporation',
        'GOOGL': 'Alphabet Inc.',
        'AMZN': 'Amazon.com Inc.',
        'NVDA': 'NVIDIA Corporation',
        'META': 'Meta Platforms Inc.',
        'TSLA': 'Tesla Inc.',
        'BRK-B': 'Berkshire Hathaway Inc.',
        'V': 'Visa Inc.',
        'JNJ': 'Johnson & Johnson',
        'JPM': 'JPMorgan Chase & Co.',
        'UNH': 'UnitedHealth Group Inc.',
        'PG': 'Procter & Gamble Co.',
        'HD': 'Home Depot Inc.',
        'MA': 'Mastercard Inc.',
        'DIS': 'Walt Disney Co.',
        'NFLX': 'Netflix Inc.',
        'PYPL': 'PayPal Holdings Inc.',
        'ADBE': 'Adobe Inc.',
        'CRM': 'Salesforce Inc.',
        'INTC': 'Intel Corporation',
        'AMD': 'Advanced Micro Devices Inc.',
        'BA': 'Boeing Co.',
        'KO': 'Coca-Cola Co.',
        'PEP': 'PepsiCo Inc.',
        'WMT': 'Walmart Inc.',
        'COST': 'Costco Wholesale Corp.',
        'NKE': 'Nike Inc.',
        'MCD': "McDonald's Corp.",
        'SBUX': 'Starbucks Corp.',
        'SPY': 'SPDR S&P 500 ETF',
        'QQQ': 'Invesco QQQ Trust',
        'VTI': 'Vanguard Total Stock Market ETF',
        'VOO': 'Vanguard S&P 500 ETF',
        'IWM': 'iShares Russell 2000 ETF',
        'BTC-USD': 'Bitcoin USD',
        'ETH-USD': 'Ethereum USD',
        'SOL-USD': 'Solana USD',
        'DOGE-USD': 'Dogecoin USD',
        'XRP-USD': 'XRP USD',
    }

    query = query.upper()
    results = []

    for symbol, name in stocks_db.items():
        if query in symbol or query.lower() in name.lower():
            results.append({
                'symbol': symbol,
                'name': name,
                'type': 'crypto' if '-USD' in symbol else 'etf' if symbol in ['SPY', 'QQQ', 'VTI', 'VOO', 'IWM'] else 'stock'
            })

    return results[:10]


# Metric explanations for learning
METRIC_EXPLANATIONS = {
    'price': "The current trading price of the stock.",
    'market_cap': "Market Capitalization = Price × Total Shares. It represents the total value of the company. Large cap (>$10B) companies are typically more stable.",
    'pe_ratio': "Price-to-Earnings Ratio = Price / Earnings Per Share. Shows how much you're paying for $1 of earnings. Higher P/E might mean the stock is expensive or investors expect growth.",
    'eps': "Earnings Per Share = Company's Profit / Total Shares. Higher EPS generally means more profitable company.",
    'dividend_yield': "The annual dividend payment as a percentage of the stock price. A 2% yield means you'd get $2/year for every $100 invested.",
    'volume': "The number of shares traded today. High volume means lots of buying/selling activity.",
    'fifty_two_week_high': "The highest price this stock has traded at in the past year.",
    'fifty_two_week_low': "The lowest price this stock has traded at in the past year.",
    'fifty_day_avg': "The average closing price over the last 50 trading days. Used to identify trends.",
    'two_hundred_day_avg': "The average closing price over the last 200 trading days. A key indicator for long-term trends.",
    'beta': "Measures how much a stock moves compared to the market. Beta > 1 means more volatile than market.",
}


def get_metric_explanation(metric: str) -> str:
    """Get plain-English explanation for a metric"""
    return METRIC_EXPLANATIONS.get(metric, "No explanation available.")
