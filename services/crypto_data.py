"""
Crypto Data Service
Fetches cryptocurrency data using CoinGecko API (free, no key needed)
"""
import requests
import pandas as pd
from typing import Dict, List, Optional
from datetime import datetime
import streamlit as st


COINGECKO_BASE_URL = "https://api.coingecko.com/api/v3"

# Mapping of common symbols to CoinGecko IDs
CRYPTO_ID_MAP = {
    'BTC': 'bitcoin',
    'ETH': 'ethereum',
    'BNB': 'binancecoin',
    'XRP': 'ripple',
    'ADA': 'cardano',
    'DOGE': 'dogecoin',
    'SOL': 'solana',
    'DOT': 'polkadot',
    'MATIC': 'matic-network',
    'LTC': 'litecoin',
    'SHIB': 'shiba-inu',
    'AVAX': 'avalanche-2',
    'LINK': 'chainlink',
    'ATOM': 'cosmos',
    'UNI': 'uniswap',
}


def get_coingecko_id(symbol: str) -> str:
    """Convert symbol to CoinGecko ID"""
    symbol = symbol.upper().replace('-USD', '')
    return CRYPTO_ID_MAP.get(symbol, symbol.lower())


@st.cache_data(ttl=60)
def get_crypto_price(symbol: str) -> Dict:
    """
    Get current crypto price

    Args:
        symbol: Crypto symbol (e.g., 'BTC', 'ETH', 'BTC-USD')

    Returns:
        Dictionary with price data
    """
    try:
        coin_id = get_coingecko_id(symbol)
        url = f"{COINGECKO_BASE_URL}/simple/price"
        params = {
            'ids': coin_id,
            'vs_currencies': 'usd',
            'include_24hr_change': 'true',
            'include_24hr_vol': 'true',
            'include_market_cap': 'true'
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if coin_id in data:
            coin_data = data[coin_id]
            return {
                'symbol': symbol.upper(),
                'price': coin_data.get('usd'),
                'change_pct': coin_data.get('usd_24h_change'),
                'volume_24h': coin_data.get('usd_24h_vol'),
                'market_cap': coin_data.get('usd_market_cap')
            }

        return {'error': 'Coin not found', 'symbol': symbol}

    except Exception as e:
        return {'error': str(e), 'symbol': symbol}


@st.cache_data(ttl=300)
def get_crypto_info(symbol: str) -> Dict:
    """
    Get comprehensive crypto information

    Args:
        symbol: Crypto symbol

    Returns:
        Dictionary with detailed crypto info
    """
    try:
        coin_id = get_coingecko_id(symbol)
        url = f"{COINGECKO_BASE_URL}/coins/{coin_id}"
        params = {
            'localization': 'false',
            'tickers': 'false',
            'community_data': 'false',
            'developer_data': 'false'
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        market_data = data.get('market_data', {})

        return {
            'symbol': data.get('symbol', '').upper(),
            'name': data.get('name'),
            'price': market_data.get('current_price', {}).get('usd'),
            'market_cap': market_data.get('market_cap', {}).get('usd'),
            'market_cap_rank': data.get('market_cap_rank'),
            'volume_24h': market_data.get('total_volume', {}).get('usd'),
            'change_24h': market_data.get('price_change_percentage_24h'),
            'change_7d': market_data.get('price_change_percentage_7d'),
            'change_30d': market_data.get('price_change_percentage_30d'),
            'ath': market_data.get('ath', {}).get('usd'),
            'ath_date': market_data.get('ath_date', {}).get('usd'),
            'ath_change_pct': market_data.get('ath_change_percentage', {}).get('usd'),
            'atl': market_data.get('atl', {}).get('usd'),
            'circulating_supply': market_data.get('circulating_supply'),
            'total_supply': market_data.get('total_supply'),
            'max_supply': market_data.get('max_supply'),
            'description': data.get('description', {}).get('en', ''),
            'website': data.get('links', {}).get('homepage', [None])[0],
            'image': data.get('image', {}).get('large'),
        }

    except Exception as e:
        return {'error': str(e), 'symbol': symbol}


@st.cache_data(ttl=300)
def get_crypto_history(symbol: str, days: int = 365) -> pd.DataFrame:
    """
    Get historical crypto data

    Args:
        symbol: Crypto symbol
        days: Number of days of history (max 365 for free tier)

    Returns:
        DataFrame with date, price, volume, market_cap
    """
    try:
        coin_id = get_coingecko_id(symbol)
        url = f"{COINGECKO_BASE_URL}/coins/{coin_id}/market_chart"
        params = {
            'vs_currency': 'usd',
            'days': min(days, 365),  # CoinGecko free tier limit
            'interval': 'daily' if days > 90 else None
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Process prices
        df = pd.DataFrame(data['prices'], columns=['timestamp', 'Close'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        df.set_index('timestamp', inplace=True)

        # Add volume
        if 'total_volumes' in data:
            vol_df = pd.DataFrame(data['total_volumes'], columns=['timestamp', 'Volume'])
            vol_df['timestamp'] = pd.to_datetime(vol_df['timestamp'], unit='ms')
            vol_df.set_index('timestamp', inplace=True)
            df = df.join(vol_df['Volume'])

        # For candlestick compatibility, use Close for OHLC
        df['Open'] = df['Close']
        df['High'] = df['Close']
        df['Low'] = df['Close']

        return df

    except Exception as e:
        return pd.DataFrame()


@st.cache_data(ttl=60)
def get_top_cryptos(limit: int = 20) -> List[Dict]:
    """
    Get top cryptocurrencies by market cap

    Args:
        limit: Number of cryptos to return

    Returns:
        List of crypto data dictionaries
    """
    try:
        url = f"{COINGECKO_BASE_URL}/coins/markets"
        params = {
            'vs_currency': 'usd',
            'order': 'market_cap_desc',
            'per_page': limit,
            'page': 1,
            'sparkline': 'false',
            'price_change_percentage': '24h,7d'
        }

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return [{
            'symbol': coin['symbol'].upper(),
            'name': coin['name'],
            'price': coin['current_price'],
            'market_cap': coin['market_cap'],
            'rank': coin['market_cap_rank'],
            'change_24h': coin['price_change_percentage_24h'],
            'change_7d': coin.get('price_change_percentage_7d_in_currency'),
            'volume_24h': coin['total_volume'],
            'image': coin['image']
        } for coin in data]

    except Exception as e:
        return []


@st.cache_data(ttl=3600)
def search_cryptos(query: str) -> List[Dict]:
    """
    Search for cryptocurrencies

    Args:
        query: Search term

    Returns:
        List of matching cryptos
    """
    try:
        url = f"{COINGECKO_BASE_URL}/search"
        params = {'query': query}

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return [{
            'symbol': coin['symbol'].upper(),
            'name': coin['name'],
            'id': coin['id'],
            'market_cap_rank': coin.get('market_cap_rank'),
            'image': coin.get('thumb')
        } for coin in data.get('coins', [])[:10]]

    except Exception as e:
        return []


# Crypto metric explanations
CRYPTO_EXPLANATIONS = {
    'market_cap': "Total value of all coins in circulation (Price × Circulating Supply). Higher market cap usually means more established and less volatile.",
    'volume_24h': "Total value of trades in the last 24 hours. High volume means lots of activity and easier to buy/sell.",
    'circulating_supply': "Number of coins currently available for trading. Some coins have a max supply (like Bitcoin's 21M), others don't.",
    'max_supply': "The maximum number of coins that will ever exist. Scarcity can affect price - Bitcoin has 21M max, Ethereum has no cap.",
    'ath': "All-Time High - the highest price this crypto has ever reached.",
    'ath_change_pct': "How far below the all-time high the current price is. -50% means it's half of its peak price.",
}


def get_crypto_explanation(metric: str) -> str:
    """Get plain-English explanation for a crypto metric"""
    return CRYPTO_EXPLANATIONS.get(metric, "No explanation available.")
