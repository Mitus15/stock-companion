"""
Learning Center Page
Educational content about investing
"""
import streamlit as st
import sys
sys.path.append('..')

from components.glossary import (
    get_all_terms, get_terms_by_category, get_categories,
    search_glossary, get_glossary_term
)

st.set_page_config(page_title="Learn - Stock Companion", page_icon="📚", layout="wide")

st.title("📚 Learning Center")
st.markdown("Everything you need to know about investing, explained simply")

# Navigation tabs
tab1, tab2, tab3, tab4 = st.tabs(["📖 Glossary", "🎓 Courses", "❓ FAQ", "📊 Quizzes"])

# ===== GLOSSARY TAB =====
with tab1:
    st.subheader("Investment Glossary")
    st.markdown("50+ terms explained in plain English")

    # Search
    search = st.text_input("🔍 Search terms...", placeholder="Try: P/E ratio, ETF, dividend...")

    if search:
        results = search_glossary(search)
        if results:
            for term, data in results.items():
                with st.expander(f"**{term}** - {data['short']}"):
                    st.markdown(f"**Definition:** {data['long']}")
                    if data.get('example'):
                        st.markdown(f"**Example:** {data['example']}")
                    st.caption(f"Category: {data['category']}")
        else:
            st.info("No matching terms found. Try a different search.")
    else:
        # Browse by category
        categories = get_categories()
        selected_category = st.selectbox("Browse by category:", ["All"] + categories)

        if selected_category == "All":
            terms = get_all_terms()
        else:
            terms = get_terms_by_category(selected_category)

        # Display terms
        for term, data in sorted(terms.items()):
            with st.expander(f"**{term}** - {data['short']}"):
                st.markdown(f"**Definition:** {data['long']}")
                if data.get('example'):
                    st.info(f"💡 **Example:** {data['example']}")
                st.caption(f"Category: {data['category']}")

# ===== COURSES TAB =====
with tab2:
    st.subheader("Learning Modules")

    # Course 1: Basics
    with st.expander("🌱 **Module 1: Stock Market Basics**", expanded=True):
        st.markdown("""
        ### What is the Stock Market?

        The stock market is like a giant marketplace where people buy and sell tiny pieces of companies.

        **Key Concepts:**

        #### 1. What is a Stock?
        When you buy a stock, you become a partial owner of that company.
        - Own Apple stock? You're a part-owner of Apple!
        - If the company does well, your stock becomes more valuable
        - If it does poorly, your stock loses value

        #### 2. Why Do Companies Sell Stock?
        Companies sell stock to raise money for:
        - Building new factories
        - Hiring employees
        - Developing new products
        - Expanding to new markets

        #### 3. How Do You Make Money?
        Two main ways:
        1. **Capital Gains**: Buy low, sell high
           - Buy at $50, sell at $75 = $25 profit per share
        2. **Dividends**: Some companies share profits
           - Like getting a small paycheck just for owning the stock

        #### 4. What is an Index?
        An index tracks a group of stocks to show how "the market" is doing.
        - **S&P 500**: 500 large US companies
        - **NASDAQ**: Tech-heavy companies
        - **Dow Jones**: 30 major companies

        ---
        ✅ **You learned:** Stocks are ownership, markets are marketplaces, indexes track groups
        """)

    # Course 2: Reading Stock Info
    with st.expander("📊 **Module 2: Reading Stock Information**"):
        st.markdown("""
        ### Understanding What the Numbers Mean

        When you look at a stock, you'll see lots of numbers. Here's what matters:

        #### Price & Change
        - **Current Price**: What it costs to buy one share right now
        - **Change**: How much it moved today (in dollars and %)
        - Green = up, Red = down

        #### Key Metrics

        **Market Cap** = Company Size
        - Large cap (>$10B): Apple, Microsoft - stable, slower growth
        - Mid cap ($2-10B): Medium companies - balanced risk/reward
        - Small cap (<$2B): Smaller companies - more volatile, higher potential

        **P/E Ratio** = Price vs Earnings
        - Low P/E (<15): Might be undervalued OR company has problems
        - Medium P/E (15-25): Fairly valued
        - High P/E (>25): Expensive OR high growth expected

        Think of it like buying a house:
        - P/E is like price-to-rent ratio
        - Paying $500K for a house that rents for $50K/year = P/E of 10

        **Volume** = Trading Activity
        - High volume: Lots of people buying/selling (liquid)
        - Low volume: Harder to buy/sell large amounts

        **52-Week Range** = Price History
        - Shows highest and lowest price in past year
        - Helps you understand if current price is high or low

        ---
        ✅ **You learned:** Market cap = size, P/E = value, Volume = activity
        """)

    # Course 3: Investment Types
    with st.expander("🎯 **Module 3: Types of Investments**"):
        st.markdown("""
        ### Different Ways to Invest

        #### Individual Stocks
        Buying shares of specific companies.

        **Pros:**
        - Potential for high returns if you pick winners
        - You control exactly what you own

        **Cons:**
        - Higher risk (one company can fail)
        - Requires research and monitoring
        - Hard to diversify with small amounts

        ---

        #### ETFs (Exchange-Traded Funds)
        A basket of stocks in one purchase.

        **Popular ETFs:**
        - SPY/VOO: Tracks S&P 500 (500 companies in one!)
        - QQQ: Tracks NASDAQ-100 (tech-heavy)
        - VTI: Total US stock market

        **Pros:**
        - Instant diversification
        - Low fees
        - Easy to buy/sell like stocks

        **Cons:**
        - Won't beat the market (you ARE the market)
        - Less exciting than picking winners

        ---

        #### Crypto
        Digital currencies like Bitcoin and Ethereum.

        **Pros:**
        - High potential returns
        - 24/7 trading
        - Decentralized (no banks)

        **Cons:**
        - Extremely volatile (50%+ swings)
        - Regulatory uncertainty
        - No fundamental value like companies

        ---

        **Recommendation for Beginners:**
        Start with ETFs (like VOO) while you learn. Add individual stocks gradually.

        ---
        ✅ **You learned:** ETFs = easy diversification, individual stocks = more work/risk
        """)

    # Course 4: Building a Portfolio
    with st.expander("🏗️ **Module 4: Building Your First Portfolio**"):
        st.markdown("""
        ### Creating a Balanced Portfolio

        #### Step 1: Determine Your Goals
        - **Timeline**: When do you need the money?
          - <5 years: Keep it safe (bonds, savings)
          - 5-10 years: Balanced (mix of stocks and bonds)
          - 10+ years: Growth focus (mostly stocks)

        - **Risk Tolerance**: How much loss can you handle?
          - Conservative: More bonds, less stocks
          - Moderate: 60/40 stocks/bonds
          - Aggressive: 90%+ stocks

        #### Step 2: Choose Your Allocation

        **Simple Portfolio Examples:**

        **Conservative (Low Risk):**
        - 40% Stocks (VOO or VTI)
        - 40% Bonds (BND)
        - 20% Cash/Money Market

        **Moderate (Balanced):**
        - 60% Stocks (VOO + some individual)
        - 30% Bonds
        - 10% Crypto (optional)

        **Aggressive (Growth):**
        - 80% Stocks
        - 15% Crypto
        - 5% Cash

        #### Step 3: Diversify Within Categories

        Don't put all your stock money in one company!

        **Diversification Ideas:**
        - Different sectors: Tech, Healthcare, Finance, Energy
        - Different sizes: Large cap, mid cap, small cap
        - Different regions: US, International, Emerging markets

        #### Step 4: Invest Regularly

        **Dollar Cost Averaging:**
        Instead of $1,200 once, invest $100/month.

        Benefits:
        - Reduces timing risk
        - Builds discipline
        - Less emotional decisions

        ---
        ✅ **You learned:** Match risk to timeline, diversify, invest regularly
        """)

    # Course 5: Common Mistakes
    with st.expander("⚠️ **Module 5: Avoiding Common Mistakes**"):
        st.markdown("""
        ### Mistakes That Cost New Investors Money

        #### 1. Trying to Time the Market
        **The Mistake:** Waiting for the "perfect" time to buy or sell.

        **Reality:** Even professionals can't consistently time the market.
        Studies show missing just the 10 best days over 20 years cuts returns in half!

        **Better Approach:** Time IN the market beats timing the market.

        ---

        #### 2. Emotional Trading
        **The Mistake:** Buying when excited (FOMO), selling when scared.

        **Reality:** This is literally "buy high, sell low" - the opposite of making money.

        **Better Approach:** Have a plan and stick to it. Turn off the news.

        ---

        #### 3. Putting All Eggs in One Basket
        **The Mistake:** Investing everything in one "hot" stock.

        **Reality:** Even great companies can fail or underperform for years.

        **Better Approach:** Diversify. No single position >10-20% of portfolio.

        ---

        #### 4. Chasing Performance
        **The Mistake:** Buying whatever went up the most recently.

        **Reality:** Past performance doesn't predict future results.
        Last year's winners are often this year's losers.

        **Better Approach:** Focus on fundamentals and your own strategy.

        ---

        #### 5. Ignoring Fees
        **The Mistake:** Not paying attention to expense ratios and fees.

        **Reality:** 1% fee difference over 30 years = 25%+ less money!

        **Better Approach:** Choose low-cost index funds (expense ratio <0.2%)

        ---

        #### 6. Not Starting
        **The Mistake:** Waiting until you "know enough" or have "enough money."

        **Reality:** Starting early matters more than starting perfectly.
        $100/month from age 25 beats $200/month from age 35.

        **Better Approach:** Start small, start now, learn as you go.

        ---
        ✅ **You learned:** Stay disciplined, diversify, keep costs low, start now
        """)

# ===== FAQ TAB =====
with tab3:
    st.subheader("Frequently Asked Questions")

    faq_data = [
        {
            "q": "How much money do I need to start investing?",
            "a": """You can start with as little as $1! Many brokers offer fractional shares, so you can buy a piece of expensive stocks like Amazon or Google.

**Recommended starting points:**
- $100-500: Start with one or two ETFs
- $500-1000: Add some individual stocks
- $1000+: Build a diversified portfolio

The key is to START, not to start big."""
        },
        {
            "q": "What's the best stock to buy?",
            "a": """There's no single "best" stock - it depends on your goals, timeline, and risk tolerance.

**For beginners, consider:**
- VOO or VTI: Broad market ETFs (diversification built-in)
- Blue chips: Apple, Microsoft, Google (large, stable)

**Avoid:**
- Penny stocks
- "Hot tips" from social media
- Anything you don't understand"""
        },
        {
            "q": "Should I invest in crypto?",
            "a": """Crypto can be part of a portfolio, but understand the risks:

**Pros:**
- Potential high returns
- Diversification from traditional assets

**Cons:**
- Extreme volatility (50%+ drops are common)
- No underlying cash flows like stocks
- Regulatory uncertainty

**If you invest in crypto:**
- Keep it to 5-15% of your portfolio max
- Only invest what you can afford to lose
- Stick to major coins (BTC, ETH) initially"""
        },
        {
            "q": "How often should I check my investments?",
            "a": """Less than you think!

**Recommended:**
- Daily: Maybe glance at major indices
- Weekly: Quick portfolio check
- Monthly: Review performance, consider rebalancing
- Quarterly: Deeper analysis, adjust strategy if needed

**Why not more?**
- Daily fluctuations are noise
- Checking too often leads to emotional decisions
- Long-term investing requires patience"""
        },
        {
            "q": "What's the difference between saving and investing?",
            "a": """**Saving:**
- Low risk, low return
- Money is easily accessible
- Examples: Savings account, money market
- Good for: Emergency fund, short-term goals

**Investing:**
- Higher risk, higher potential return
- Money may be less accessible
- Examples: Stocks, ETFs, bonds
- Good for: Retirement, long-term goals

**Rule of thumb:** Keep 3-6 months expenses in savings, invest the rest."""
        },
        {
            "q": "When should I sell a stock?",
            "a": """Sell when:
1. **Your thesis changed**: The reason you bought no longer applies
2. **Better opportunity**: You found something better (not just "hotter")
3. **Rebalancing**: One position grew too large
4. **You need the money**: For a planned expense

**Don't sell because:**
- It went down (that might be time to buy more)
- It went up a lot (winners can keep winning)
- Someone on TV said to
- You're scared or excited"""
        },
    ]

    for item in faq_data:
        with st.expander(f"**{item['q']}**"):
            st.markdown(item['a'])

# ===== QUIZ TAB =====
with tab4:
    st.subheader("Test Your Knowledge")

    # Initialize quiz state
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
        st.session_state.quiz_submitted = False

    quiz_questions = [
        {
            "question": "What does owning a stock mean?",
            "options": [
                "You loaned money to the company",
                "You own a small piece of the company",
                "You work for the company",
                "You owe money to the company"
            ],
            "correct": 1,
            "explanation": "When you buy stock, you become a partial owner (shareholder) of that company."
        },
        {
            "question": "What is an ETF?",
            "options": [
                "A type of cryptocurrency",
                "A government bond",
                "A basket of stocks that trades like a single stock",
                "A savings account"
            ],
            "correct": 2,
            "explanation": "ETFs (Exchange-Traded Funds) hold multiple stocks and trade on exchanges like individual stocks, providing easy diversification."
        },
        {
            "question": "A P/E ratio of 50 generally means:",
            "options": [
                "The stock is definitely cheap",
                "The stock is expensive OR investors expect high growth",
                "The company is losing money",
                "You should definitely buy it"
            ],
            "correct": 1,
            "explanation": "A high P/E can mean the stock is overvalued, OR that investors expect the company to grow significantly. Context matters!"
        },
        {
            "question": "What is the main benefit of diversification?",
            "options": [
                "Guarantees profits",
                "Reduces risk by spreading investments",
                "Increases returns",
                "Makes trading faster"
            ],
            "correct": 1,
            "explanation": "Diversification reduces risk because if one investment fails, others may succeed. It doesn't guarantee profits or maximum returns."
        },
        {
            "question": "Dollar cost averaging means:",
            "options": [
                "Only buying when prices are low",
                "Investing a fixed amount at regular intervals",
                "Converting all your money to dollars",
                "Only trading in dollar amounts"
            ],
            "correct": 1,
            "explanation": "Dollar cost averaging means investing a fixed amount regularly (e.g., $100/month), regardless of price. This reduces timing risk."
        },
    ]

    if not st.session_state.quiz_submitted:
        answers = []
        for i, q in enumerate(quiz_questions):
            st.markdown(f"**{i+1}. {q['question']}**")
            answer = st.radio(
                f"Select answer for question {i+1}:",
                options=q['options'],
                key=f"q_{i}",
                label_visibility="collapsed"
            )
            answers.append(q['options'].index(answer))
            st.markdown("---")

        if st.button("Submit Quiz", type="primary"):
            score = sum(1 for i, a in enumerate(answers) if a == quiz_questions[i]['correct'])
            st.session_state.quiz_score = score
            st.session_state.quiz_submitted = True
            st.session_state.quiz_answers = answers
            st.rerun()
    else:
        # Show results
        score = st.session_state.quiz_score
        total = len(quiz_questions)

        if score == total:
            st.success(f"🎉 Perfect Score! {score}/{total}")
        elif score >= total * 0.8:
            st.success(f"Great job! {score}/{total}")
        elif score >= total * 0.6:
            st.warning(f"Good effort! {score}/{total} - Review the explanations below.")
        else:
            st.error(f"Keep learning! {score}/{total} - Review the modules and try again.")

        st.markdown("### Review:")
        for i, q in enumerate(quiz_questions):
            user_answer = st.session_state.quiz_answers[i]
            correct = q['correct']

            if user_answer == correct:
                st.markdown(f"✅ **{i+1}. {q['question']}**")
                st.markdown(f"Your answer: {q['options'][user_answer]}")
            else:
                st.markdown(f"❌ **{i+1}. {q['question']}**")
                st.markdown(f"Your answer: {q['options'][user_answer]}")
                st.markdown(f"Correct answer: **{q['options'][correct]}**")

            st.info(f"💡 {q['explanation']}")
            st.markdown("---")

        if st.button("Retake Quiz"):
            st.session_state.quiz_submitted = False
            st.session_state.quiz_score = 0
            st.rerun()
