"""
Watchlist Page
Track stocks and crypto you're interested in
"""
import streamlit as st
import sys
sys.path.append('..')

from services.stock_data import get_stock_price, get_stock_info, search_stocks, get_stock_history
from services.crypto_data import get_crypto_price, get_crypto_info
from components.charts import create_candlestick_chart, create_line_chart
from components.glossary import get_glossary_term
from utils.helpers import format_large_number, format_percentage, is_crypto, get_asset_type

st.set_page_config(page_title="Watchlist - Stock Companion", page_icon="👀", layout="wide")

st.title("👀 Watchlist")
st.markdown("Track stocks and crypto you're interested in")

# Initialize session state for watchlist
if 'watchlist' not in st.session_state:
    st.session_state.watchlist = ['AAPL', 'MSFT', 'GOOGL', 'BTC-USD', 'ETH-USD']  # Default watchlist

# Search and Add Section
st.subheader("Add to Watchlist")

col1, col2 = st.columns([3, 1])

with col1:
    search_query = st.text_input(
        "Search for stocks or crypto",
        placeholder="Try: AAPL, Tesla, Bitcoin, ETH...",
        help="Enter a stock symbol or company name"
    )

with col2:
    add_directly = st.text_input(
        "Or add symbol directly",
        placeholder="e.g., NVDA",
        help="Enter exact symbol to add"
    )
    if st.button("Add", type="primary"):
        if add_directly:
            symbol = add_directly.upper()
            if symbol not in st.session_state.watchlist:
                st.session_state.watchlist.append(symbol)
                st.success(f"Added {symbol} to watchlist!")
                st.rerun()
            else:
                st.warning(f"{symbol} is already in your watchlist")

# Show search results
if search_query:
    results = search_stocks(search_query)
    if results:
        st.markdown("**Search Results:**")
        for result in results[:5]:
            col_a, col_b, col_c = st.columns([2, 2, 1])
            with col_a:
                st.write(f"**{result['symbol']}**")
            with col_b:
                st.write(result['name'])
            with col_c:
                if result['symbol'] not in st.session_state.watchlist:
                    if st.button(f"Add", key=f"add_{result['symbol']}"):
                        st.session_state.watchlist.append(result['symbol'])
                        st.success(f"Added {result['symbol']}!")
                        st.rerun()
                else:
                    st.write("✓ Added")
    else:
        st.info("No results found. Try a different search term.")

st.markdown("---")

# Current Watchlist
st.subheader("Your Watchlist")

if not st.session_state.watchlist:
    st.info("Your watchlist is empty. Add some stocks or crypto above!")
else:
    # Watchlist table
    for symbol in st.session_state.watchlist:
        with st.container():
            col1, col2, col3, col4, col5, col6 = st.columns([2, 2, 2, 2, 1, 1])

            try:
                # Get price data
                if is_crypto(symbol):
                    data = get_crypto_price(symbol)
                else:
                    data = get_stock_price(symbol)

                with col1:
                    st.markdown(f"**{symbol}**")
                    asset_type = get_asset_type(symbol)
                    st.caption(f"{'🪙 Crypto' if asset_type == 'crypto' else '📈 Stock/ETF'}")

                with col2:
                    price = data.get('price')
                    if price:
                        if price >= 1000:
                            st.metric(label="Price", value=f"${price:,.2f}")
                        else:
                            st.metric(label="Price", value=f"${price:.2f}")
                    else:
                        st.metric(label="Price", value="N/A")

                with col3:
                    change_pct = data.get('change_pct', 0)
                    st.metric(
                        label="24h Change",
                        value=f"{change_pct:+.2f}%" if change_pct else "N/A",
                        delta=f"{change_pct:.2f}%" if change_pct else None
                    )

                with col4:
                    # Mini chart (sparkline)
                    try:
                        hist = get_stock_history(symbol, '5d')
                        if not hist.empty and len(hist) > 1:
                            fig = create_line_chart(hist, title='', color='#1f77b4')
                            fig.update_layout(height=80, margin=dict(l=0,r=0,t=0,b=0))
                            fig.update_xaxes(visible=False)
                            fig.update_yaxes(visible=False)
                            st.plotly_chart(fig, use_container_width=True, key=f"chart_{symbol}")
                    except:
                        st.write("📊")

                with col5:
                    if st.button("📖", key=f"details_{symbol}", help="View details"):
                        st.session_state.selected_stock = symbol

                with col6:
                    if st.button("🗑️", key=f"remove_{symbol}", help="Remove from watchlist"):
                        st.session_state.watchlist.remove(symbol)
                        st.rerun()

            except Exception as e:
                with col1:
                    st.markdown(f"**{symbol}**")
                with col2:
                    st.write("Error loading data")
                with col6:
                    if st.button("🗑️", key=f"remove_err_{symbol}"):
                        st.session_state.watchlist.remove(symbol)
                        st.rerun()

            st.markdown("---")

# Stock Detail View
if 'selected_stock' in st.session_state and st.session_state.selected_stock:
    symbol = st.session_state.selected_stock
    st.subheader(f"📊 {symbol} Details")

    if st.button("← Back to Watchlist"):
        st.session_state.selected_stock = None
        st.rerun()

    try:
        # Get detailed info
        if is_crypto(symbol):
            info = get_crypto_info(symbol)
        else:
            info = get_stock_info(symbol)

        # Header with price
        col1, col2, col3 = st.columns([2, 1, 1])

        with col1:
            st.markdown(f"### {info.get('name', symbol)}")
            st.caption(f"Symbol: {symbol}")

        with col2:
            price = info.get('price')
            st.metric(
                label="Current Price",
                value=f"${price:,.2f}" if price else "N/A"
            )

        with col3:
            change = info.get('change_pct') or info.get('change_24h')
            if change:
                st.metric(label="Change", value=f"{change:+.2f}%", delta=f"{change:.2f}%")

        # Chart
        st.markdown("#### Price Chart")
        period = st.selectbox(
            "Time Period",
            options=['1mo', '3mo', '6mo', '1y', '2y'],
            index=3,
            help="Select how far back to show"
        )

        hist = get_stock_history(symbol, period)
        if not hist.empty:
            fig = create_candlestick_chart(hist, show_volume=True)
            st.plotly_chart(fig, use_container_width=True)

        # Key Metrics
        st.markdown("#### Key Metrics")
        st.markdown("*Hover over ℹ️ for explanations*")

        met_col1, met_col2, met_col3, met_col4 = st.columns(4)

        with met_col1:
            market_cap = info.get('market_cap')
            st.metric(
                label="Market Cap ℹ️",
                value=format_large_number(market_cap),
                help="Total value of all shares. Larger = more established company."
            )

        with met_col2:
            if not is_crypto(symbol):
                pe = info.get('pe_ratio')
                st.metric(
                    label="P/E Ratio ℹ️",
                    value=f"{pe:.1f}" if pe else "N/A",
                    help="Price / Earnings. Higher might mean expensive or high growth expected."
                )
            else:
                rank = info.get('market_cap_rank')
                st.metric(
                    label="Market Rank ℹ️",
                    value=f"#{rank}" if rank else "N/A",
                    help="Ranking by market cap. #1 is Bitcoin, #2 is Ethereum."
                )

        with met_col3:
            if not is_crypto(symbol):
                high_52 = info.get('fifty_two_week_high')
                st.metric(
                    label="52-Week High ℹ️",
                    value=f"${high_52:.2f}" if high_52 else "N/A",
                    help="Highest price in the past year."
                )
            else:
                ath = info.get('ath')
                st.metric(
                    label="All-Time High ℹ️",
                    value=f"${ath:,.2f}" if ath else "N/A",
                    help="Highest price ever reached."
                )

        with met_col4:
            if not is_crypto(symbol):
                low_52 = info.get('fifty_two_week_low')
                st.metric(
                    label="52-Week Low ℹ️",
                    value=f"${low_52:.2f}" if low_52 else "N/A",
                    help="Lowest price in the past year."
                )
            else:
                ath_change = info.get('ath_change_pct')
                st.metric(
                    label="From ATH ℹ️",
                    value=f"{ath_change:.1f}%" if ath_change else "N/A",
                    help="How far below all-time high. -50% means half of peak."
                )

        # Additional metrics row
        met_col5, met_col6, met_col7, met_col8 = st.columns(4)

        with met_col5:
            volume = info.get('volume') or info.get('volume_24h')
            st.metric(
                label="Volume ℹ️",
                value=format_large_number(volume),
                help="Trading activity. High volume = lots of buying/selling."
            )

        with met_col6:
            if not is_crypto(symbol):
                div_yield = info.get('dividend_yield')
                if div_yield:
                    st.metric(
                        label="Dividend Yield ℹ️",
                        value=f"{div_yield*100:.2f}%",
                        help="Annual dividend as % of price. Higher = more income."
                    )
                else:
                    st.metric(label="Dividend Yield", value="None")
            else:
                supply = info.get('circulating_supply')
                if supply:
                    st.metric(
                        label="Circulating Supply ℹ️",
                        value=format_large_number(supply).replace('$', ''),
                        help="Coins currently available. Affects scarcity."
                    )

        with met_col7:
            if not is_crypto(symbol):
                avg_50 = info.get('fifty_day_avg')
                st.metric(
                    label="50-Day Avg ℹ️",
                    value=f"${avg_50:.2f}" if avg_50 else "N/A",
                    help="Average price over 50 days. Price above = short-term uptrend."
                )
            else:
                change_7d = info.get('change_7d')
                st.metric(
                    label="7-Day Change ℹ️",
                    value=f"{change_7d:.1f}%" if change_7d else "N/A",
                    help="Price change over the past week."
                )

        with met_col8:
            if not is_crypto(symbol):
                avg_200 = info.get('two_hundred_day_avg')
                st.metric(
                    label="200-Day Avg ℹ️",
                    value=f"${avg_200:.2f}" if avg_200 else "N/A",
                    help="Average price over 200 days. Price above = long-term uptrend."
                )
            else:
                change_30d = info.get('change_30d')
                st.metric(
                    label="30-Day Change ℹ️",
                    value=f"{change_30d:.1f}%" if change_30d else "N/A",
                    help="Price change over the past month."
                )

        # Company/Crypto description
        description = info.get('description')
        if description:
            st.markdown("#### About")
            st.write(description[:500] + "..." if len(description) > 500 else description)

        # Sector info (stocks only)
        if not is_crypto(symbol):
            sector = info.get('sector')
            industry = info.get('industry')
            if sector or industry:
                st.markdown(f"**Sector:** {sector or 'N/A'} | **Industry:** {industry or 'N/A'}")

    except Exception as e:
        st.error(f"Error loading details: {str(e)}")

# Learning Section
st.markdown("---")
st.subheader("💡 Understanding Your Watchlist")

with st.expander("How to use the Watchlist"):
    st.markdown("""
    ### Building Your Watchlist

    1. **Start with what you know**: Add companies you use daily (Apple, Google, Amazon)
    2. **Diversify**: Add different sectors - don't just watch tech stocks
    3. **Include benchmarks**: Add SPY to compare your picks against the market
    4. **Watch before buying**: Track stocks for a while before investing

    ### What to Look For

    - **Consistent growth**: Is the price trending up over months/years?
    - **Reasonable P/E**: Compare to industry average (tech: ~25, utilities: ~15)
    - **Volume**: Healthy trading volume means easy to buy/sell
    - **Near 52-week low?**: Could be a buying opportunity (or a warning!)
    """)

with st.expander("Reading the metrics"):
    st.markdown("""
    ### Quick Guide to Metrics

    | Metric | Good Sign | Warning Sign |
    |--------|-----------|--------------|
    | P/E Ratio | 15-25 for mature companies | >50 might be overvalued |
    | Market Cap | >$10B = stable | <$1B = more volatile |
    | Volume | Consistent, not spiking | Sudden huge spikes |
    | Dividend | 2-4% is healthy | >8% might be unsustainable |
    | 52-Week Range | Trading in middle | At extreme highs/lows |

    Remember: No single metric tells the whole story!
    """)
