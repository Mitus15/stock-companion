"""
Paper Trading Page
Practice trading with virtual money
"""
import streamlit as st
import pandas as pd
from datetime import datetime
import sys
sys.path.append('..')

from services.stock_data import get_stock_price, search_stocks
from services.crypto_data import get_crypto_price
from components.charts import create_performance_chart, create_line_chart
from utils.helpers import format_large_number, is_crypto

st.set_page_config(page_title="Paper Trading - Stock Companion", page_icon="📝", layout="wide")

st.title("📝 Paper Trading")
st.markdown("Practice trading with $10,000 virtual money - no real money at risk!")

# Initialize paper trading account
if 'paper_account' not in st.session_state:
    st.session_state.paper_account = {
        'cash': 10000.00,
        'starting_cash': 10000.00,
        'positions': {},  # {symbol: {quantity, avg_cost}}
        'trades': [],  # List of trade history
        'created_at': datetime.now()
    }

account = st.session_state.paper_account

# Helper functions
def get_current_price(symbol):
    """Get current price for a symbol"""
    try:
        if is_crypto(symbol):
            data = get_crypto_price(symbol)
        else:
            data = get_stock_price(symbol)
        return data.get('price')
    except:
        return None

def calculate_portfolio_value():
    """Calculate total portfolio value"""
    total = account['cash']
    for symbol, position in account['positions'].items():
        price = get_current_price(symbol)
        if price:
            total += position['quantity'] * price
    return total

def execute_buy(symbol, quantity, price):
    """Execute a buy order"""
    cost = quantity * price

    if cost > account['cash']:
        return False, "Insufficient funds"

    account['cash'] -= cost

    if symbol in account['positions']:
        pos = account['positions'][symbol]
        total_cost = (pos['quantity'] * pos['avg_cost']) + cost
        total_qty = pos['quantity'] + quantity
        pos['quantity'] = total_qty
        pos['avg_cost'] = total_cost / total_qty
    else:
        account['positions'][symbol] = {
            'quantity': quantity,
            'avg_cost': price
        }

    account['trades'].append({
        'timestamp': datetime.now(),
        'action': 'BUY',
        'symbol': symbol,
        'quantity': quantity,
        'price': price,
        'total': cost
    })

    return True, f"Bought {quantity} {symbol} at ${price:.2f}"

def execute_sell(symbol, quantity, price):
    """Execute a sell order"""
    if symbol not in account['positions']:
        return False, "You don't own this asset"

    pos = account['positions'][symbol]
    if quantity > pos['quantity']:
        return False, f"You only own {pos['quantity']:.4f} shares"

    proceeds = quantity * price
    account['cash'] += proceeds

    pos['quantity'] -= quantity
    if pos['quantity'] <= 0.0001:  # Nearly zero, remove position
        del account['positions'][symbol]

    account['trades'].append({
        'timestamp': datetime.now(),
        'action': 'SELL',
        'symbol': symbol,
        'quantity': quantity,
        'price': price,
        'total': proceeds
    })

    return True, f"Sold {quantity} {symbol} at ${price:.2f}"

# Account Summary
st.subheader("Account Summary")

portfolio_value = calculate_portfolio_value()
total_gain = portfolio_value - account['starting_cash']
gain_pct = (total_gain / account['starting_cash']) * 100

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Portfolio Value",
        value=f"${portfolio_value:,.2f}",
        delta=f"{gain_pct:+.2f}%",
        help="Total value of cash + investments"
    )

with col2:
    st.metric(
        label="Cash Available",
        value=f"${account['cash']:,.2f}",
        help="Money available to invest"
    )

with col3:
    invested = portfolio_value - account['cash']
    st.metric(
        label="Invested",
        value=f"${invested:,.2f}",
        help="Money currently in stocks/crypto"
    )

with col4:
    gain_color = "normal" if total_gain >= 0 else "inverse"
    st.metric(
        label="Total P&L",
        value=f"${total_gain:+,.2f}",
        delta=f"{gain_pct:+.2f}% from start",
        delta_color=gain_color,
        help="Profit or Loss since you started"
    )

# Reset Account Button
if st.button("🔄 Reset Account to $10,000"):
    st.session_state.paper_account = {
        'cash': 10000.00,
        'starting_cash': 10000.00,
        'positions': {},
        'trades': [],
        'created_at': datetime.now()
    }
    st.success("Account reset!")
    st.rerun()

st.markdown("---")

# Trading Interface
st.subheader("Place a Trade")

trade_col1, trade_col2 = st.columns(2)

with trade_col1:
    st.markdown("### Buy")

    buy_symbol = st.text_input(
        "Symbol to Buy",
        placeholder="e.g., AAPL, BTC-USD",
        key="buy_symbol"
    ).upper()

    if buy_symbol:
        buy_price = get_current_price(buy_symbol)
        if buy_price:
            st.write(f"Current Price: **${buy_price:,.2f}**")

            max_shares = account['cash'] / buy_price
            buy_quantity = st.number_input(
                "Quantity",
                min_value=0.0,
                max_value=max_shares,
                step=0.01,
                key="buy_qty",
                help=f"Max you can buy: {max_shares:.4f}"
            )

            if buy_quantity > 0:
                total_cost = buy_quantity * buy_price
                st.write(f"Total Cost: **${total_cost:,.2f}**")

                if st.button("🟢 Buy", type="primary", key="buy_btn"):
                    success, msg = execute_buy(buy_symbol, buy_quantity, buy_price)
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)
        else:
            st.error("Could not find price for this symbol")

with trade_col2:
    st.markdown("### Sell")

    if account['positions']:
        sell_symbol = st.selectbox(
            "Symbol to Sell",
            options=list(account['positions'].keys()),
            key="sell_symbol"
        )

        if sell_symbol:
            pos = account['positions'][sell_symbol]
            sell_price = get_current_price(sell_symbol)

            if sell_price:
                st.write(f"Current Price: **${sell_price:,.2f}**")
                st.write(f"You own: **{pos['quantity']:.4f}** (avg cost: ${pos['avg_cost']:.2f})")

                sell_quantity = st.number_input(
                    "Quantity to Sell",
                    min_value=0.0,
                    max_value=pos['quantity'],
                    value=pos['quantity'],
                    step=0.01,
                    key="sell_qty"
                )

                if sell_quantity > 0:
                    proceeds = sell_quantity * sell_price
                    cost_basis = sell_quantity * pos['avg_cost']
                    profit = proceeds - cost_basis

                    st.write(f"Proceeds: **${proceeds:,.2f}**")
                    profit_color = "🟢" if profit >= 0 else "🔴"
                    st.write(f"Profit/Loss: {profit_color} **${profit:+,.2f}**")

                    if st.button("🔴 Sell", type="secondary", key="sell_btn"):
                        success, msg = execute_sell(sell_symbol, sell_quantity, sell_price)
                        if success:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)
    else:
        st.info("You don't have any positions to sell yet.")

st.markdown("---")

# Current Positions
st.subheader("Current Positions")

if account['positions']:
    for symbol, pos in account['positions'].items():
        current_price = get_current_price(symbol)
        if current_price:
            market_value = pos['quantity'] * current_price
            cost_basis = pos['quantity'] * pos['avg_cost']
            gain = market_value - cost_basis
            gain_pct = (gain / cost_basis) * 100

            col1, col2, col3, col4, col5 = st.columns(5)

            with col1:
                st.markdown(f"**{symbol}**")

            with col2:
                st.write(f"Qty: {pos['quantity']:.4f}")

            with col3:
                st.write(f"Avg Cost: ${pos['avg_cost']:.2f}")
                st.write(f"Current: ${current_price:.2f}")

            with col4:
                st.write(f"Value: ${market_value:,.2f}")

            with col5:
                color = "🟢" if gain >= 0 else "🔴"
                st.write(f"{color} ${gain:+,.2f} ({gain_pct:+.2f}%)")

    st.markdown("---")
else:
    st.info("No positions yet. Make your first trade above!")

# Trade History
st.subheader("Trade History")

if account['trades']:
    trades_df = pd.DataFrame(account['trades'])
    trades_df['timestamp'] = pd.to_datetime(trades_df['timestamp']).dt.strftime('%Y-%m-%d %H:%M')

    # Display most recent first
    for trade in reversed(account['trades'][-10:]):
        col1, col2, col3, col4, col5 = st.columns(5)

        action_color = "🟢" if trade['action'] == 'BUY' else "🔴"

        with col1:
            st.write(trade['timestamp'].strftime('%m/%d %H:%M'))
        with col2:
            st.write(f"{action_color} {trade['action']}")
        with col3:
            st.write(trade['symbol'])
        with col4:
            st.write(f"{trade['quantity']:.4f} @ ${trade['price']:.2f}")
        with col5:
            st.write(f"${trade['total']:,.2f}")

    if len(account['trades']) > 10:
        st.caption(f"Showing last 10 of {len(account['trades'])} trades")
else:
    st.info("No trades yet. Your trade history will appear here.")

# Learning Section
st.markdown("---")
st.subheader("💡 Paper Trading Guide")

with st.expander("Why Paper Trade?"):
    st.markdown("""
    ### Benefits of Paper Trading

    1. **Learn without risk**: Make mistakes without losing real money
    2. **Test strategies**: Try different approaches to see what works
    3. **Build confidence**: Get comfortable with buying/selling
    4. **Understand emotions**: Feel the fear/greed without consequences

    ### How to Use Paper Trading Effectively

    1. **Treat it like real money**: Make decisions as if it were real
    2. **Track your reasoning**: Write down WHY you make each trade
    3. **Review your trades**: What worked? What didn't?
    4. **Graduate slowly**: Start with small real money when ready
    """)

with st.expander("Order Types Explained"):
    st.markdown("""
    ### Market Order (What we use here)

    A market order buys/sells immediately at the current price.

    **Pros:**
    - Guaranteed to execute
    - Simple and fast

    **Cons:**
    - Price might be slightly different than shown (slippage)
    - Not ideal for large orders

    ### Limit Order (For real trading)

    A limit order only executes at your specified price or better.

    **Example:**
    - Stock is at $100
    - You set limit buy at $95
    - Order only fills if price drops to $95

    **When to use:**
    - You want a specific price
    - You're patient and not in a rush
    """)

with st.expander("Common Beginner Mistakes"):
    st.markdown("""
    ### Mistakes to Avoid

    1. **Overtrading**: Trading too often eats into profits (fees + bad timing)

    2. **FOMO (Fear Of Missing Out)**: Buying because something is going up
       - Often leads to buying at the top

    3. **Panic selling**: Selling because something is going down
       - Often leads to selling at the bottom

    4. **Not diversifying**: Putting all money in one stock
       - If it tanks, you lose everything

    5. **Ignoring fees**: In real trading, fees add up
       - Commission-free doesn't mean cost-free (bid-ask spread)

    6. **Checking too often**: Daily price movements are noise
       - Focus on long-term trends
    """)

st.caption("💡 Paper trading helps you practice, but real trading involves emotions that paper trading can't replicate!")
