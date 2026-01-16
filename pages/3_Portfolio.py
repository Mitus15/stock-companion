"""
Portfolio Page
Track your real holdings, see performance and allocation
"""
import streamlit as st
import pandas as pd
import sys
sys.path.append('..')

from services.stock_data import get_stock_price
from services.crypto_data import get_crypto_price
from components.charts import create_pie_chart, create_performance_chart
from utils.helpers import format_large_number, format_percentage, is_crypto, calculate_portfolio_metrics

st.set_page_config(page_title="Portfolio - Stock Companion", page_icon="💼", layout="wide")

st.title("💼 Portfolio Tracker")
st.markdown("Track your real investments and see how you're doing")

# Initialize portfolio in session state
if 'portfolio' not in st.session_state:
    st.session_state.portfolio = []

# Add Holding Section
st.subheader("Add a Holding")

with st.expander("➕ Add New Investment", expanded=len(st.session_state.portfolio) == 0):
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        new_symbol = st.text_input(
            "Symbol",
            placeholder="e.g., AAPL",
            help="Stock or crypto symbol"
        ).upper()

    with col2:
        new_quantity = st.number_input(
            "Quantity",
            min_value=0.0,
            step=0.01,
            help="How many shares/coins you own"
        )

    with col3:
        new_cost = st.number_input(
            "Average Cost ($)",
            min_value=0.0,
            step=0.01,
            help="Average price you paid per share"
        )

    with col4:
        st.write("")  # Spacer
        st.write("")  # Spacer
        if st.button("Add Holding", type="primary"):
            if new_symbol and new_quantity > 0 and new_cost > 0:
                # Check if already exists
                existing = next((h for h in st.session_state.portfolio if h['symbol'] == new_symbol), None)
                if existing:
                    # Update existing - calculate new average cost
                    total_value = (existing['quantity'] * existing['avg_cost']) + (new_quantity * new_cost)
                    total_qty = existing['quantity'] + new_quantity
                    existing['quantity'] = total_qty
                    existing['avg_cost'] = total_value / total_qty
                    st.success(f"Updated {new_symbol} position!")
                else:
                    st.session_state.portfolio.append({
                        'symbol': new_symbol,
                        'quantity': new_quantity,
                        'avg_cost': new_cost
                    })
                    st.success(f"Added {new_symbol} to portfolio!")
                st.rerun()
            else:
                st.error("Please fill in all fields")

    st.info("💡 **Tip:** Enter your average cost per share. If you bought at different prices, calculate the average.")

st.markdown("---")

# Portfolio Overview
if st.session_state.portfolio:
    # Fetch current prices
    prices = {}
    for holding in st.session_state.portfolio:
        symbol = holding['symbol']
        try:
            if is_crypto(symbol):
                data = get_crypto_price(symbol)
            else:
                data = get_stock_price(symbol)
            prices[symbol] = data.get('price', holding['avg_cost'])
        except:
            prices[symbol] = holding['avg_cost']

    # Calculate portfolio metrics
    metrics = calculate_portfolio_metrics(st.session_state.portfolio, prices)

    # Summary metrics
    st.subheader("Portfolio Summary")

    sum_col1, sum_col2, sum_col3, sum_col4 = st.columns(4)

    with sum_col1:
        st.metric(
            label="Total Value",
            value=f"${metrics['total_value']:,.2f}",
            help="Current market value of all holdings"
        )

    with sum_col2:
        st.metric(
            label="Total Cost",
            value=f"${metrics['total_cost']:,.2f}",
            help="Total amount you invested"
        )

    with sum_col3:
        gain_color = "normal" if metrics['total_gain'] >= 0 else "inverse"
        st.metric(
            label="Total Gain/Loss",
            value=f"${metrics['total_gain']:,.2f}",
            delta=f"{metrics['gain_pct']:.2f}%",
            delta_color=gain_color,
            help="Profit or loss (not including dividends)"
        )

    with sum_col4:
        st.metric(
            label="Return",
            value=f"{metrics['gain_pct']:+.2f}%",
            help="Percentage return on your investment"
        )

    st.markdown("---")

    # Holdings Table
    st.subheader("Your Holdings")

    # Build dataframe for display
    holdings_data = []
    for holding in st.session_state.portfolio:
        symbol = holding['symbol']
        qty = holding['quantity']
        cost = holding['avg_cost']
        current = prices.get(symbol, cost)

        market_value = qty * current
        cost_basis = qty * cost
        gain = market_value - cost_basis
        gain_pct = (gain / cost_basis * 100) if cost_basis > 0 else 0

        holdings_data.append({
            'Symbol': symbol,
            'Quantity': qty,
            'Avg Cost': cost,
            'Current Price': current,
            'Market Value': market_value,
            'Gain/Loss': gain,
            'Return %': gain_pct
        })

    df = pd.DataFrame(holdings_data)

    # Display table with formatting
    for idx, row in df.iterrows():
        col1, col2, col3, col4, col5, col6, col7, col8 = st.columns([2, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5, 0.5])

        with col1:
            st.markdown(f"**{row['Symbol']}**")

        with col2:
            st.write(f"{row['Quantity']:.4f}")

        with col3:
            st.write(f"${row['Avg Cost']:.2f}")

        with col4:
            st.write(f"${row['Current Price']:.2f}")

        with col5:
            st.write(f"${row['Market Value']:.2f}")

        with col6:
            gain = row['Gain/Loss']
            color = "🟢" if gain >= 0 else "🔴"
            st.write(f"{color} ${gain:+,.2f}")

        with col7:
            ret = row['Return %']
            color = "🟢" if ret >= 0 else "🔴"
            st.write(f"{color} {ret:+.2f}%")

        with col8:
            if st.button("🗑️", key=f"del_{row['Symbol']}"):
                st.session_state.portfolio = [h for h in st.session_state.portfolio if h['symbol'] != row['Symbol']]
                st.rerun()

    st.markdown("---")

    # Allocation Chart
    st.subheader("Portfolio Allocation")

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        # Pie chart by value
        labels = [h['Symbol'] for h in st.session_state.portfolio]
        values = [h['quantity'] * prices.get(h['symbol'], h['avg_cost']) for h in st.session_state.portfolio]

        fig = create_pie_chart(labels, values, title="Allocation by Value")
        st.plotly_chart(fig, use_container_width=True)

    with col_chart2:
        # Asset type breakdown
        stocks_value = sum(
            h['quantity'] * prices.get(h['symbol'], h['avg_cost'])
            for h in st.session_state.portfolio
            if not is_crypto(h['symbol'])
        )
        crypto_value = sum(
            h['quantity'] * prices.get(h['symbol'], h['avg_cost'])
            for h in st.session_state.portfolio
            if is_crypto(h['symbol'])
        )

        if stocks_value > 0 or crypto_value > 0:
            fig = create_pie_chart(
                ['Stocks/ETFs', 'Crypto'],
                [stocks_value, crypto_value],
                title="Stocks vs Crypto"
            )
            st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👆 Add your first holding above to start tracking your portfolio!")

    # Sample portfolio for demo
    st.markdown("---")
    st.subheader("Example Portfolio")
    st.markdown("Here's what a diversified portfolio might look like:")

    example_data = {
        'Asset': ['VOO (S&P 500 ETF)', 'QQQ (NASDAQ ETF)', 'VTI (Total Market)', 'BTC-USD', 'ETH-USD'],
        'Allocation': ['40%', '20%', '20%', '15%', '5%'],
        'Type': ['Stock ETF', 'Stock ETF', 'Stock ETF', 'Crypto', 'Crypto'],
        'Risk': ['Medium', 'Medium-High', 'Medium', 'High', 'High']
    }
    st.table(pd.DataFrame(example_data))

# Learning Section
st.markdown("---")
st.subheader("💡 Portfolio Management Tips")

with st.expander("Understanding Your Portfolio"):
    st.markdown("""
    ### Key Concepts

    **Cost Basis**: The total amount you paid for an investment.
    - If you buy 10 shares at $50 and 10 more at $60, your average cost is $55

    **Unrealized Gain/Loss**: Profit or loss you'd have IF you sold now.
    - It's only 'realized' when you actually sell

    **Diversification**: Spreading risk across different assets.
    - If one investment drops, others might not

    ### Portfolio Health Checklist

    ✅ No single stock is more than 20% of portfolio
    ✅ Mix of different sectors (tech, healthcare, finance)
    ✅ Some stable assets (index funds, bonds)
    ✅ Matches your risk tolerance and timeline
    """)

with st.expander("Rebalancing Your Portfolio"):
    st.markdown("""
    ### What is Rebalancing?

    Over time, winners grow and losers shrink, changing your allocation.

    **Example:**
    - Started: 60% stocks, 40% bonds
    - After gains: 75% stocks, 25% bonds
    - Rebalance: Sell some stocks, buy bonds to return to 60/40

    ### When to Rebalance

    1. **Time-based**: Every quarter or year
    2. **Threshold-based**: When allocation drifts 5%+ from target
    3. **Life changes**: New job, marriage, retirement approaching

    ### Benefits

    - Maintains your risk level
    - Forces "sell high, buy low" behavior
    - Keeps emotions out of decisions
    """)

with st.expander("Tax Considerations"):
    st.markdown("""
    ### Important Tax Notes

    **Capital Gains Tax** applies when you sell for a profit:
    - **Short-term** (held <1 year): Taxed as regular income
    - **Long-term** (held >1 year): Lower tax rate (0-20%)

    **Tax-Loss Harvesting**: Selling losers to offset gains
    - Can reduce your tax bill
    - Can't buy the same stock back for 30 days ("wash sale rule")

    **Dividends** are also taxable
    - Qualified dividends: Lower rate
    - Ordinary dividends: Regular income rate

    ⚠️ This is not tax advice. Consult a tax professional!
    """)
