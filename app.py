"""
Stock Trading Companion
A personal finance learning and trading app
"""
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Stock Companion",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }
    .green-text { color: #00c853; }
    .red-text { color: #ff1744; }
    .tooltip {
        position: relative;
        display: inline-block;
        border-bottom: 1px dotted #666;
        cursor: help;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("📈 Stock Companion")
    st.markdown("---")
    st.markdown("### Your investing journey starts here!")
    st.markdown("""
    **Quick Links:**
    - 🏠 Dashboard - Market overview
    - 👀 Watchlist - Track stocks
    - 💼 Portfolio - Your holdings
    - 📝 Paper Trading - Practice
    - 📚 Learn - Education center
    - 📰 News - Market updates
    """)
    st.markdown("---")
    st.caption("Built for learning investing")

# Main content
st.markdown('<p class="main-header">Welcome to Stock Companion!</p>', unsafe_allow_html=True)

st.markdown("""
### Your Personal Finance Learning Hub

This app is designed to help you learn about investing while building real skills:

🎯 **Track Stocks & Crypto** - Add your favorite assets to your watchlist and understand what the numbers mean

📊 **Interactive Charts** - Visualize price movements with explanations of patterns

💰 **Paper Trading** - Practice with $10,000 virtual money before risking real cash

📚 **Learning Center** - Understand investing concepts with plain-English explanations

---

### Getting Started

1. **Start with the Dashboard** to see an overview of the markets
2. **Add stocks to your Watchlist** that you're curious about
3. **Try Paper Trading** to practice buying and selling
4. **Visit the Learn section** whenever you see something you don't understand

👈 Use the sidebar to navigate between pages!
""")

# Quick market preview
st.markdown("---")
st.subheader("📊 Quick Market Check")

col1, col2, col3, col4 = st.columns(4)

# Import the stock service for quick data
try:
    from services.stock_data import get_market_summary
    market_data = get_market_summary()

    with col1:
        spy = market_data.get('SPY', {})
        change_color = "green-text" if spy.get('change_pct', 0) >= 0 else "red-text"
        st.metric(
            label="S&P 500 (SPY)",
            value=f"${spy.get('price', 'N/A')}",
            delta=f"{spy.get('change_pct', 0):.2f}%"
        )

    with col2:
        qqq = market_data.get('QQQ', {})
        st.metric(
            label="NASDAQ (QQQ)",
            value=f"${qqq.get('price', 'N/A')}",
            delta=f"{qqq.get('change_pct', 0):.2f}%"
        )

    with col3:
        btc = market_data.get('BTC-USD', {})
        st.metric(
            label="Bitcoin",
            value=f"${btc.get('price', 'N/A'):,.0f}" if btc.get('price') else "N/A",
            delta=f"{btc.get('change_pct', 0):.2f}%"
        )

    with col4:
        eth = market_data.get('ETH-USD', {})
        st.metric(
            label="Ethereum",
            value=f"${eth.get('price', 'N/A'):,.0f}" if eth.get('price') else "N/A",
            delta=f"{eth.get('change_pct', 0):.2f}%"
        )

except Exception as e:
    st.info("Market data will appear here once you set up your API keys. Check the .env.example file!")

# Learning tip of the day
st.markdown("---")
st.subheader("💡 Learning Tip")

import random
tips = [
    ("What is a Stock?", "A stock represents ownership in a company. When you buy a stock, you become a partial owner (shareholder) of that company."),
    ("What is an ETF?", "An ETF (Exchange-Traded Fund) is a basket of stocks that trades like a single stock. It's a great way to diversify without buying many individual stocks."),
    ("What is Market Cap?", "Market Cap = Stock Price × Total Shares. It tells you the total value of a company. Large cap (>$10B) companies are usually more stable than small caps."),
    ("What is P/E Ratio?", "Price-to-Earnings ratio shows how much you pay for $1 of a company's earnings. A high P/E might mean the stock is expensive or investors expect high growth."),
    ("What is Diversification?", "Don't put all your eggs in one basket! Diversification means spreading your investments across different assets to reduce risk."),
    ("What is Dollar Cost Averaging?", "Instead of investing all at once, invest a fixed amount regularly (e.g., $100/month). This reduces the impact of market volatility."),
]

tip_title, tip_content = random.choice(tips)
st.info(f"**{tip_title}**\n\n{tip_content}")

st.markdown("---")
st.caption("Remember: This app is for learning. Always do your own research before investing real money!")
