"""
News Page
Financial news and market updates
"""
import streamlit as st
import requests
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import sys
sys.path.append('..')

load_dotenv()

st.set_page_config(page_title="News - Stock Companion", page_icon="📰", layout="wide")

st.title("📰 Market News")
st.markdown("Stay informed about market-moving events")


def fetch_finnhub_news(category: str = "general") -> list:
    """Fetch news from Finnhub API"""
    api_key = os.getenv('FINNHUB_API_KEY')
    if not api_key:
        return None

    url = "https://finnhub.io/api/v1/news"
    params = {
        'category': category,
        'token': api_key
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except:
        return None


def fetch_company_news(symbol: str) -> list:
    """Fetch news for a specific company"""
    api_key = os.getenv('FINNHUB_API_KEY')
    if not api_key:
        return None

    today = datetime.now()
    week_ago = today - timedelta(days=7)

    url = "https://finnhub.io/api/v1/company-news"
    params = {
        'symbol': symbol,
        'from': week_ago.strftime('%Y-%m-%d'),
        'to': today.strftime('%Y-%m-%d'),
        'token': api_key
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except:
        return None


# Check if API key is configured
api_key = os.getenv('FINNHUB_API_KEY')

if not api_key:
    st.warning("""
    ⚠️ **News API not configured**

    To see real-time financial news:
    1. Get a free API key from [Finnhub](https://finnhub.io)
    2. Add it to your `.env` file: `FINNHUB_API_KEY=your_key_here`
    3. Restart the app

    Meanwhile, here's some general market wisdom and tips!
    """)

    # Show educational content instead
    st.markdown("---")
    st.subheader("📚 Market News 101")

    st.markdown("""
    ### How News Affects Stock Prices

    Stock prices move based on supply and demand. News affects investor sentiment,
    which changes buying and selling behavior.

    #### Types of Market-Moving News

    **Company-Specific News:**
    - **Earnings Reports**: Quarterly profit/loss announcements
      - Beat expectations → Usually goes up
      - Miss expectations → Usually goes down
    - **Product Launches**: New products can drive growth
    - **Management Changes**: CEO leaving can create uncertainty
    - **Mergers & Acquisitions**: Can go either way

    **Economic News:**
    - **Interest Rates**: Fed raises rates → Stocks often fall
    - **Employment Data**: Strong jobs → Economy healthy → Stocks up
    - **Inflation Reports**: High inflation → Fed might raise rates → Stocks nervous
    - **GDP Growth**: Strong growth → Bullish for stocks

    **Global Events:**
    - **Geopolitical**: Wars, trade disputes
    - **Pandemics**: COVID-19 crashed markets in 2020
    - **Natural Disasters**: Can affect specific industries
    """)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        ### 🟢 Good News Examples

        - "Apple beats earnings expectations by 15%"
        - "Fed signals rate cuts ahead"
        - "Unemployment falls to 50-year low"
        - "Company announces stock buyback"
        - "New product exceeds sales targets"
        """)

    with col2:
        st.markdown("""
        ### 🔴 Bad News Examples

        - "Company misses revenue estimates"
        - "SEC launches investigation"
        - "CEO resigns unexpectedly"
        - "Major product recall announced"
        - "Inflation hits 40-year high"
        """)

    st.markdown("---")

    st.subheader("💡 How to Read Financial News")

    with st.expander("Separating Signal from Noise"):
        st.markdown("""
        Not all news matters equally. Here's how to filter:

        **High Impact:**
        - Federal Reserve decisions
        - Major earnings reports
        - Significant economic data
        - Industry-changing regulations

        **Medium Impact:**
        - Analyst upgrades/downgrades
        - Executive interviews
        - Industry trends

        **Low Impact (Often Noise):**
        - Daily price predictions
        - "Hot stock tips"
        - Social media hype
        - Most opinion pieces

        **Rule of thumb:** If it's causing FOMO or panic, it's probably noise.
        """)

    with st.expander("Common News Traps"):
        st.markdown("""
        ### Watch Out For:

        1. **Clickbait Headlines**
           - "This stock will 10x!" (rarely true)
           - "Market crash imminent!" (fear sells)

        2. **Hindsight Analysis**
           - "Here's why the market fell today" (often wrong)
           - Anyone can explain things after they happen

        3. **Pump and Dump**
           - Coordinated hype to inflate prices
           - Common in penny stocks and crypto

        4. **Recency Bias**
           - News makes recent events seem more important
           - Long-term trends matter more than daily noise

        ### Better Approach:
        - Focus on company fundamentals
        - Ignore daily noise
        - Have a plan and stick to it
        """)

else:
    # News categories
    st.subheader("📊 Market News")

    category = st.selectbox(
        "News Category",
        options=['general', 'forex', 'crypto', 'merger'],
        format_func=lambda x: {
            'general': '🌍 General Market News',
            'forex': '💱 Forex & Currency',
            'crypto': '🪙 Cryptocurrency',
            'merger': '🤝 Mergers & Acquisitions'
        }.get(x, x)
    )

    news = fetch_finnhub_news(category)

    if news:
        for article in news[:15]:
            col1, col2 = st.columns([3, 1])

            with col1:
                # Title with link
                st.markdown(f"### [{article.get('headline', 'No title')}]({article.get('url', '#')})")

                # Summary
                summary = article.get('summary', '')
                if summary:
                    st.write(summary[:300] + "..." if len(summary) > 300 else summary)

                # Source and time
                source = article.get('source', 'Unknown')
                timestamp = article.get('datetime', 0)
                if timestamp:
                    time_str = datetime.fromtimestamp(timestamp).strftime('%b %d, %Y %H:%M')
                else:
                    time_str = "Unknown time"

                st.caption(f"📰 {source} | 🕐 {time_str}")

            with col2:
                # Image if available
                image_url = article.get('image')
                if image_url:
                    try:
                        st.image(image_url, width=150)
                    except:
                        pass

            st.markdown("---")
    else:
        st.error("Could not fetch news. Please check your API key.")

    # Company-specific news
    st.markdown("---")
    st.subheader("🔍 Company News")

    symbol = st.text_input(
        "Enter stock symbol",
        placeholder="e.g., AAPL, MSFT, GOOGL"
    ).upper()

    if symbol:
        company_news = fetch_company_news(symbol)

        if company_news:
            st.markdown(f"**Recent news for {symbol}:**")

            for article in company_news[:10]:
                st.markdown(f"**[{article.get('headline', 'No title')}]({article.get('url', '#')})**")

                summary = article.get('summary', '')
                if summary:
                    st.write(summary[:200] + "..." if len(summary) > 200 else summary)

                timestamp = article.get('datetime', 0)
                if timestamp:
                    time_str = datetime.fromtimestamp(timestamp).strftime('%b %d, %Y')
                    st.caption(f"🕐 {time_str} | 📰 {article.get('source', 'Unknown')}")

                st.markdown("---")
        else:
            st.info(f"No recent news found for {symbol}")

# Learning section
st.markdown("---")
st.subheader("💡 News & Investing Tips")

with st.expander("How to Use News in Your Investing"):
    st.markdown("""
    ### Do's and Don'ts

    **DO:**
    - ✅ Stay informed about companies you own
    - ✅ Understand the context behind price moves
    - ✅ Use news to learn about industries
    - ✅ Wait before reacting (sleep on it)

    **DON'T:**
    - ❌ Trade based on headlines
    - ❌ React emotionally to scary news
    - ❌ Chase "hot tips"
    - ❌ Check news constantly

    ### Warren Buffett's Approach
    > "If you aren't willing to own a stock for 10 years, don't even think about owning it for 10 minutes."

    News creates short-term noise. Focus on long-term fundamentals.
    """)

with st.expander("Reliable News Sources"):
    st.markdown("""
    ### Recommended Sources

    **For General Market News:**
    - Bloomberg
    - Reuters
    - Wall Street Journal
    - Financial Times

    **For Company Research:**
    - SEC Filings (official company reports)
    - Company investor relations pages
    - Earnings call transcripts

    **For Learning:**
    - Investopedia
    - Khan Academy (finance courses)
    - The Motley Fool (educational content)

    ### Sources to Be Careful With:
    - Social media "tips"
    - YouTube stock gurus
    - Anonymous forums
    - Paid promotional content
    """)

st.caption("News is for information, not for making trading decisions. Always do your own research!")
