"""
Helper Utilities
Common functions used across the app
"""
from typing import Optional, Union
import streamlit as st


def format_large_number(num: Optional[Union[int, float]]) -> str:
    """
    Format large numbers with K, M, B, T suffixes

    Args:
        num: Number to format

    Returns:
        Formatted string (e.g., "1.5B", "250K")
    """
    if num is None:
        return "N/A"

    if abs(num) >= 1e12:
        return f"${num/1e12:.2f}T"
    elif abs(num) >= 1e9:
        return f"${num/1e9:.2f}B"
    elif abs(num) >= 1e6:
        return f"${num/1e6:.2f}M"
    elif abs(num) >= 1e3:
        return f"${num/1e3:.2f}K"
    else:
        return f"${num:.2f}"


def format_percentage(num: Optional[float], include_sign: bool = True) -> str:
    """
    Format a number as percentage

    Args:
        num: Number to format
        include_sign: Whether to include + for positive numbers

    Returns:
        Formatted percentage string
    """
    if num is None:
        return "N/A"

    if include_sign and num > 0:
        return f"+{num:.2f}%"
    return f"{num:.2f}%"


def format_price(price: Optional[float], decimals: int = 2) -> str:
    """
    Format a price with dollar sign

    Args:
        price: Price to format
        decimals: Number of decimal places

    Returns:
        Formatted price string
    """
    if price is None:
        return "N/A"

    if price >= 1000:
        return f"${price:,.{decimals}f}"
    return f"${price:.{decimals}f}"


def get_change_color(change: Optional[float]) -> str:
    """
    Get color based on positive/negative change

    Args:
        change: The change value

    Returns:
        Color string (green, red, or gray)
    """
    if change is None:
        return "gray"
    return "green" if change >= 0 else "red"


def display_metric_with_tooltip(
    label: str,
    value: str,
    tooltip: str,
    delta: Optional[str] = None
):
    """
    Display a metric with an info tooltip

    Args:
        label: Metric label
        value: Metric value
        tooltip: Explanation text
        delta: Optional delta value
    """
    col1, col2 = st.columns([4, 1])
    with col1:
        if delta:
            st.metric(label=label, value=value, delta=delta)
        else:
            st.metric(label=label, value=value)
    with col2:
        st.markdown(f'<span title="{tooltip}">ℹ️</span>', unsafe_allow_html=True)


def calculate_portfolio_metrics(holdings: list, prices: dict) -> dict:
    """
    Calculate portfolio metrics from holdings

    Args:
        holdings: List of holding dicts with symbol, quantity, avg_cost
        prices: Dict of current prices {symbol: price}

    Returns:
        Dict with total_value, total_cost, total_gain, gain_pct
    """
    total_value = 0
    total_cost = 0

    for holding in holdings:
        symbol = holding['symbol']
        quantity = holding['quantity']
        avg_cost = holding['avg_cost']

        current_price = prices.get(symbol, avg_cost)

        total_value += quantity * current_price
        total_cost += quantity * avg_cost

    total_gain = total_value - total_cost
    gain_pct = (total_gain / total_cost * 100) if total_cost > 0 else 0

    return {
        'total_value': total_value,
        'total_cost': total_cost,
        'total_gain': total_gain,
        'gain_pct': gain_pct
    }


def is_crypto(symbol: str) -> bool:
    """Check if a symbol is cryptocurrency"""
    crypto_suffixes = ['-USD', '-USDT', '-BTC', '-ETH']
    crypto_symbols = ['BTC', 'ETH', 'SOL', 'DOGE', 'XRP', 'ADA', 'DOT', 'MATIC', 'AVAX', 'LINK']

    symbol = symbol.upper()
    if any(symbol.endswith(suffix) for suffix in crypto_suffixes):
        return True
    if symbol in crypto_symbols:
        return True
    return False


def get_asset_type(symbol: str) -> str:
    """Determine if symbol is stock, ETF, or crypto"""
    etf_symbols = ['SPY', 'QQQ', 'VOO', 'VTI', 'IWM', 'DIA', 'VGT', 'ARKK', 'XLF', 'XLE', 'XLK']

    symbol = symbol.upper()
    if is_crypto(symbol):
        return 'crypto'
    if symbol in etf_symbols or symbol.endswith('ETF'):
        return 'etf'
    return 'stock'
