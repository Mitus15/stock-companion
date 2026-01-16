"""
Dashboard Page
Market overview with key indices, top movers, and portfolio summary
"""
import streamlit as st
import sys
sys.path.append('..')

from services.stock_data import get_market_summary, get_top_movers, get_stock_history
from services.crypto_data import get_top_cryptos
from components.charts import create_line_chart, create_bar_chart
from utils.helpers import format_large_number, format_percentage

st.set_page_config(page_title="Dashboard - Stock Companion", page_icon="📊", layout="wide")

st.title("📊 Market Dashboard")
st.markdown("Get a quick overview of what's happening in the markets")

# Market Summary Section
st.subheader("Market Summary")

col1, col2, col3, col4, col5 = st.columns(5)

try:
    market_data = get_market_summary()

    with col1:
        spy = market_data.get('SPY', {})
        st.metric(
            label="S&P 500 (SPY)",
            value=f"${spy.get('price', 'N/A')}",
            delta=f"{spy.get('change_pct', 0):.2f}%"
        )
        with st.expander("What is this?"):
            st.write("The S&P 500 tracks 500 of the largest US companies. It's the most common benchmark for 'the market'.")

    with col2:
        qqq = market_data.get('QQQ', {})
        st.metric(
            label="NASDAQ (QQQ)",
            value=f"${qqq.get('price', 'N/A')}",
            delta=f"{qqq.get('change_pct', 0):.2f}%"
        )
        with st.expander("What is this?"):
            st.write("The NASDAQ-100 tracks 100 large tech-heavy companies. More volatile than S&P 500.")

    with col3:
        dia = market_data.get('DIA', {})
        st.metric(
            label="Dow Jones (DIA)",
            value=f"${dia.get('price', 'N/A')}",
            delta=f"{dia.get('change_pct', 0):.2f}%"
        )
        with st.expander("What is this?"):
            st.write("The Dow Jones tracks 30 large, well-established companies. The oldest major index.")

    with col4:
        btc = market_data.get('BTC-USD', {})
        btc_price = btc.get('price')
        st.metric(
            label="Bitcoin (BTC)",
            value=f"${btc_price:,.0f}" if btc_price else "N/A",
            delta=f"{btc.get('change_pct', 0):.2f}%"
        )
        with st.expander("What is this?"):
            st.write("Bitcoin is the largest cryptocurrency by market cap. Often seen as 'digital gold'.")

    with col5:
        eth = market_data.get('ETH-USD', {})
        eth_price = eth.get('price')
        st.metric(
            label="Ethereum (ETH)",
            value=f"${eth_price:,.0f}" if eth_price else "N/A",
            delta=f"{eth.get('change_pct', 0):.2f}%"
        )
        with st.expander("What is this?"):
            st.write("Ethereum is the second largest crypto. Powers smart contracts and DeFi apps.")

except Exception as e:
    st.error(f"Error loading market data: {str(e)}")
    st.info("Make sure you have internet connection and try refreshing.")

st.markdown("---")

# Charts Section
st.subheader("Market Trends")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("**S&P 500 - Past Year**")
    try:
        spy_hist = get_stock_history('SPY', '1y')
        if not spy_hist.empty:
            fig = create_line_chart(spy_hist, title='', color='#1f77b4')
            st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error("Could not load chart")

with chart_col2:
    st.markdown("**Bitcoin - Past Year**")
    try:
        btc_hist = get_stock_history('BTC-USD', '1y')
        if not btc_hist.empty:
            fig = create_line_chart(btc_hist, title='', color='#f7931a')
            st.plotly_chart(fig, use_container_width=True)
    except Exception as e:
        st.error("Could not load chart")

st.markdown("---")

# Top Movers Section
st.subheader("Today's Top Movers")

movers_col1, movers_col2 = st.columns(2)

try:
    movers = get_top_movers(limit=5)

    with movers_col1:
        st.markdown("**🚀 Top Gainers**")
        gainers = movers.get('gainers', [])
        if gainers:
            for stock in gainers:
                col_a, col_b, col_c = st.columns([2, 1, 1])
                with col_a:
                    st.write(f"**{stock['symbol']}**")
                with col_b:
                    st.write(f"${stock['price']:.2f}")
                with col_c:
                    st.write(f"🟢 +{stock['change_pct']:.2f}%")
        else:
            st.info("No gainer data available")

    with movers_col2:
        st.markdown("**📉 Top Losers**")
        losers = movers.get('losers', [])
        if losers:
            for stock in losers:
                col_a, col_b, col_c = st.columns([2, 1, 1])
                with col_a:
                    st.write(f"**{stock['symbol']}**")
                with col_b:
                    st.write(f"${stock['price']:.2f}")
                with col_c:
                    st.write(f"🔴 {stock['change_pct']:.2f}%")
        else:
            st.info("No loser data available")

except Exception as e:
    st.error(f"Error loading movers: {str(e)}")

st.markdown("---")

# Top Cryptocurrencies
st.subheader("Top Cryptocurrencies")

try:
    cryptos = get_top_cryptos(limit=10)
    if cryptos:
        crypto_cols = st.columns(5)
        for i, crypto in enumerate(cryptos[:10]):
            with crypto_cols[i % 5]:
                change = crypto.get('change_24h', 0)
                change_str = f"+{change:.1f}%" if change >= 0 else f"{change:.1f}%"
                change_emoji = "🟢" if change >= 0 else "🔴"

                st.markdown(f"""
                **{crypto['symbol']}**
                ${crypto['price']:,.2f}
                {change_emoji} {change_str}
                """)
except Exception as e:
    st.info("Crypto data unavailable")

st.markdown("---")

# Learning Section
st.subheader("💡 Understanding the Dashboard")

with st.expander("What do these numbers mean?"):
    st.markdown("""
    ### Index ETFs Explained

    - **SPY (S&P 500 ETF)**: Tracks 500 largest US companies. If SPY is up 1%, 'the market' is up ~1%.
      A good benchmark for your portfolio performance.

    - **QQQ (NASDAQ-100 ETF)**: Tech-heavy index. More volatile than SPY. If you like tech, watch this.

    - **DIA (Dow Jones ETF)**: 30 large 'blue chip' companies. Oldest index, less comprehensive than S&P 500.

    ### What the Colors Mean

    - 🟢 **Green**: Price went UP compared to yesterday's close
    - 🔴 **Red**: Price went DOWN compared to yesterday's close

    ### Key Takeaways

    1. **Don't panic** over daily movements - long-term matters more
    2. **Compare** your portfolio to SPY to see if you're beating 'the market'
    3. **Diversification** means your portfolio won't move exactly like any single index
    """)

with st.expander("What is a 'normal' day in the market?"):
    st.markdown("""
    - **Small moves (±0.5%)**: Very normal, nothing to worry about
    - **Medium moves (±1-2%)**: Common, might be news or earnings
    - **Large moves (±3%+)**: Notable event, check the news
    - **Huge moves (±5%+)**: Rare, major economic event or crisis

    Remember: The market goes up more often than it goes down historically!
    """)

st.caption("Data updates every few minutes. Last refresh: just now")
