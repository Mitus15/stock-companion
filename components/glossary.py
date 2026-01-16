"""
Glossary Component
50+ investing terms with simple explanations
"""


GLOSSARY = {
    # Basic Terms
    "Stock": {
        "short": "A share of ownership in a company",
        "long": "When you buy a stock, you become a partial owner (shareholder) of that company. If the company does well, your stock can increase in value. Some stocks also pay dividends - regular payments to shareholders.",
        "example": "If Apple has 1 billion shares and you own 100 shares, you own 0.00001% of Apple.",
        "category": "Basics"
    },
    "Share": {
        "short": "A single unit of stock ownership",
        "long": "A share represents one unit of ownership in a company. The total number of shares determines how ownership is divided. You can buy fractional shares (less than one share) with many brokers.",
        "example": "You might buy 10 shares of Tesla at $200 each = $2,000 total investment.",
        "category": "Basics"
    },
    "Portfolio": {
        "short": "All of your investments combined",
        "long": "Your portfolio is the collection of all stocks, bonds, ETFs, crypto, and other investments you own. A diversified portfolio spreads risk across different assets.",
        "example": "Your portfolio might include: 50% stocks, 30% ETFs, 20% crypto.",
        "category": "Basics"
    },
    "Broker": {
        "short": "A company that lets you buy and sell stocks",
        "long": "A brokerage firm is the middleman between you and the stock market. Popular brokers include Robinhood, Fidelity, Charles Schwab, and TD Ameritrade. Many now offer commission-free trading.",
        "example": "You open an account with a broker, deposit money, and use their app to buy stocks.",
        "category": "Basics"
    },
    "Exchange": {
        "short": "A marketplace where stocks are traded",
        "long": "Stock exchanges like NYSE (New York Stock Exchange) and NASDAQ are where buyers and sellers meet to trade stocks. Crypto exchanges like Coinbase and Binance do the same for cryptocurrencies.",
        "example": "Apple trades on NASDAQ, while Coca-Cola trades on NYSE.",
        "category": "Basics"
    },
    "Ticker Symbol": {
        "short": "A short code that identifies a stock",
        "long": "Every publicly traded company has a unique ticker symbol. It's like a company's abbreviation in the stock market. Symbols are usually 1-5 letters.",
        "example": "AAPL = Apple, MSFT = Microsoft, GOOGL = Google, TSLA = Tesla",
        "category": "Basics"
    },

    # Price & Trading Terms
    "Bid": {
        "short": "The highest price a buyer will pay",
        "long": "The bid price is what buyers are currently willing to pay for a stock. When you sell, you typically get the bid price.",
        "example": "If the bid is $99.50 and ask is $100, you'd sell at $99.50.",
        "category": "Trading"
    },
    "Ask": {
        "short": "The lowest price a seller will accept",
        "long": "The ask (or offer) price is what sellers want for their shares. When you buy, you typically pay the ask price.",
        "example": "If the ask is $100.50, that's the price you'd pay to buy.",
        "category": "Trading"
    },
    "Spread": {
        "short": "The difference between bid and ask",
        "long": "The bid-ask spread is the gap between what buyers offer and sellers want. A smaller spread usually means a more liquid (easy to trade) stock.",
        "example": "Bid $99.50, Ask $100 = Spread of $0.50",
        "category": "Trading"
    },
    "Market Order": {
        "short": "Buy or sell immediately at current price",
        "long": "A market order executes right away at the best available price. Fast but you might pay slightly more (or get slightly less) than expected.",
        "example": "You place a market order to buy AAPL - you get shares immediately at whatever the current price is.",
        "category": "Trading"
    },
    "Limit Order": {
        "short": "Buy or sell only at a specific price",
        "long": "A limit order only executes if the stock reaches your specified price. You have more control but the order might not fill if the price never reaches your limit.",
        "example": "Set a limit buy for AAPL at $150. You'll only buy if the price drops to $150 or below.",
        "category": "Trading"
    },
    "Stop Loss": {
        "short": "Auto-sell if price drops to a level",
        "long": "A stop-loss order automatically sells your stock if it falls to a certain price, limiting your losses. It's a risk management tool.",
        "example": "Buy at $100, set stop-loss at $90. If it drops to $90, it auto-sells to prevent bigger losses.",
        "category": "Trading"
    },
    "Volume": {
        "short": "Number of shares traded",
        "long": "Volume shows how many shares changed hands during a time period. High volume means lots of activity - can indicate strong interest or big news.",
        "example": "Apple might trade 80 million shares daily. A small company might only trade 100,000.",
        "category": "Trading"
    },

    # Valuation Metrics
    "Market Cap": {
        "short": "Total value of a company's shares",
        "long": "Market Capitalization = Stock Price × Total Shares Outstanding. It tells you how big a company is. Large-cap (>$10B) companies are usually more stable than small-caps.",
        "example": "If Apple has 15 billion shares at $200 each, market cap = $3 trillion.",
        "category": "Valuation"
    },
    "P/E Ratio": {
        "short": "Price compared to earnings",
        "long": "Price-to-Earnings Ratio = Stock Price / Earnings Per Share. Shows how much you pay for $1 of earnings. High P/E could mean overvalued OR that investors expect growth.",
        "example": "P/E of 25 means you pay $25 for every $1 the company earns. Average S&P 500 P/E is ~20-25.",
        "category": "Valuation"
    },
    "EPS": {
        "short": "Profit per share of stock",
        "long": "Earnings Per Share = Company's Profit / Total Shares. Higher EPS generally means more profitable. Watch for EPS growth over time.",
        "example": "If a company earns $1B with 100M shares, EPS = $10.",
        "category": "Valuation"
    },
    "P/B Ratio": {
        "short": "Price compared to book value",
        "long": "Price-to-Book Ratio compares stock price to the company's net assets (what it owns minus debts). P/B under 1 might mean undervalued.",
        "example": "P/B of 2 means you're paying $2 for every $1 of company assets.",
        "category": "Valuation"
    },
    "Dividend": {
        "short": "Cash payment to shareholders",
        "long": "Some companies share profits with shareholders through regular dividend payments. Usually paid quarterly. Not all companies pay dividends - growth companies often reinvest instead.",
        "example": "A $1 quarterly dividend on 100 shares = $400/year in dividend income.",
        "category": "Valuation"
    },
    "Dividend Yield": {
        "short": "Dividend as percentage of price",
        "long": "Dividend Yield = Annual Dividend / Stock Price. Shows the cash return from dividends alone. High yields (4%+) can be attractive but watch for 'yield traps'.",
        "example": "Stock at $100 paying $3/year in dividends = 3% yield.",
        "category": "Valuation"
    },

    # Market Terms
    "Bull Market": {
        "short": "Market is going up",
        "long": "A bull market is when stocks are rising, typically 20%+ from recent lows. Named after how bulls attack (horns up). Associated with optimism and economic growth.",
        "example": "2009-2020 was one of the longest bull markets in history.",
        "category": "Market"
    },
    "Bear Market": {
        "short": "Market is going down",
        "long": "A bear market is when stocks fall 20%+ from recent highs. Named after how bears attack (swipe down). Associated with fear and economic weakness.",
        "example": "The 2008 financial crisis and early 2020 COVID crash were bear markets.",
        "category": "Market"
    },
    "Volatility": {
        "short": "How much prices swing up and down",
        "long": "Volatility measures price fluctuations. High volatility = big swings, more risk but also more opportunity. The VIX index tracks market volatility.",
        "example": "Crypto is highly volatile - Bitcoin might move 5-10% in a day. Blue-chip stocks are less volatile.",
        "category": "Market"
    },
    "Liquidity": {
        "short": "How easily you can buy or sell",
        "long": "A liquid asset can be quickly bought or sold without affecting the price much. Apple stock is very liquid. A small-cap penny stock might not be.",
        "example": "High liquidity = tight bid-ask spread, easy to trade large amounts.",
        "category": "Market"
    },
    "Blue Chip": {
        "short": "Large, stable, well-known company",
        "long": "Blue-chip stocks are shares of large, reputable companies with long track records. They're considered safer investments. Term comes from poker (blue chips are highest value).",
        "example": "Apple, Microsoft, Johnson & Johnson, Coca-Cola are blue-chip stocks.",
        "category": "Market"
    },

    # Investment Types
    "ETF": {
        "short": "A basket of stocks in one trade",
        "long": "Exchange-Traded Fund holds multiple stocks and trades like a single stock. Great for diversification. Lower fees than mutual funds. Can track indices, sectors, or themes.",
        "example": "SPY holds 500 stocks mirroring the S&P 500. One purchase = instant diversification.",
        "category": "Investment Types"
    },
    "Index Fund": {
        "short": "Fund that tracks a market index",
        "long": "An index fund mirrors a market index like S&P 500 or NASDAQ. Passive investing - low fees, matches market performance. Warren Buffett recommends these for most investors.",
        "example": "VOO tracks the S&P 500. If the index goes up 10%, VOO goes up ~10%.",
        "category": "Investment Types"
    },
    "Mutual Fund": {
        "short": "Pooled money managed by professionals",
        "long": "Mutual funds pool money from many investors and hire managers to pick stocks. Higher fees than ETFs. Can be actively managed (trying to beat market) or passive.",
        "example": "You invest $1,000 in a mutual fund that holds 100 different stocks.",
        "category": "Investment Types"
    },
    "Bond": {
        "short": "A loan you make to a company or government",
        "long": "Bonds are debt securities. You lend money and receive interest payments, plus your principal back at maturity. Generally safer than stocks but lower returns.",
        "example": "A 10-year Treasury bond might pay 4% interest annually.",
        "category": "Investment Types"
    },

    # Strategies
    "Diversification": {
        "short": "Don't put all eggs in one basket",
        "long": "Spreading investments across different assets, sectors, and geographies to reduce risk. If one investment fails, others may succeed.",
        "example": "Instead of 100% in tech stocks, own some healthcare, finance, international stocks too.",
        "category": "Strategy"
    },
    "Dollar Cost Averaging": {
        "short": "Invest fixed amounts regularly",
        "long": "DCA means investing a set amount at regular intervals regardless of price. Reduces timing risk - you buy more shares when cheap, fewer when expensive.",
        "example": "Invest $500/month in an index fund instead of $6,000 all at once.",
        "category": "Strategy"
    },
    "Buy and Hold": {
        "short": "Buy stocks and keep them long-term",
        "long": "A passive strategy of buying quality investments and holding them for years/decades. Ignores short-term volatility. Warren Buffett's preferred approach.",
        "example": "Buy index funds and hold for 20+ years, regardless of market ups and downs.",
        "category": "Strategy"
    },
    "Rebalancing": {
        "short": "Adjusting portfolio back to target mix",
        "long": "Over time, some investments grow faster than others, throwing off your target allocation. Rebalancing sells winners and buys laggards to restore balance.",
        "example": "Target: 60% stocks, 40% bonds. After gains: 70% stocks. Sell stocks, buy bonds to return to 60/40.",
        "category": "Strategy"
    },

    # Risk Terms
    "Risk Tolerance": {
        "short": "How much loss you can handle",
        "long": "Your ability to stomach investment losses without panicking. Young investors can typically take more risk (more time to recover). Near retirement = less risk.",
        "example": "High risk tolerance: OK with 30% drops. Low: uncomfortable with 10% drops.",
        "category": "Risk"
    },
    "Drawdown": {
        "short": "Drop from peak to lowest point",
        "long": "Maximum drawdown measures the biggest decline from a portfolio's highest value to its lowest. Important for understanding worst-case scenarios.",
        "example": "Portfolio peaked at $100K, dropped to $70K = 30% drawdown.",
        "category": "Risk"
    },
    "Hedge": {
        "short": "Protection against losses",
        "long": "Hedging uses one investment to offset potential losses in another. Like insurance for your portfolio.",
        "example": "Own stocks but also buy puts (options) that profit if stocks fall.",
        "category": "Risk"
    },

    # Technical Analysis
    "Support": {
        "short": "Price floor where buying increases",
        "long": "A support level is a price where a stock tends to stop falling because buyers step in. Think of it as a floor. Breaking support can signal further declines.",
        "example": "Stock bounces off $50 multiple times - $50 is a support level.",
        "category": "Technical"
    },
    "Resistance": {
        "short": "Price ceiling where selling increases",
        "long": "A resistance level is a price where a stock tends to stop rising because sellers appear. Think of it as a ceiling. Breaking resistance can signal further gains.",
        "example": "Stock fails to break $100 three times - $100 is resistance.",
        "category": "Technical"
    },
    "Moving Average": {
        "short": "Average price over a time period",
        "long": "Moving averages smooth out price data to show trends. Common ones: 50-day MA (short-term), 200-day MA (long-term). Price above MA = bullish signal.",
        "example": "If stock price crosses above 200-day MA, some see it as a buy signal.",
        "category": "Technical"
    },
    "RSI": {
        "short": "Shows if stock is overbought/oversold",
        "long": "Relative Strength Index ranges 0-100. Above 70 = potentially overbought (might fall). Below 30 = potentially oversold (might rise). Not perfect but useful.",
        "example": "RSI hits 80 after big rally - might be due for a pullback.",
        "category": "Technical"
    },

    # Crypto Specific
    "Blockchain": {
        "short": "Digital ledger that records transactions",
        "long": "A decentralized database that stores transactions across many computers. Transparent, secure, and tamper-resistant. Foundation of all cryptocurrencies.",
        "example": "Every Bitcoin transaction is recorded on the Bitcoin blockchain forever.",
        "category": "Crypto"
    },
    "Wallet": {
        "short": "Where you store cryptocurrency",
        "long": "A crypto wallet holds your private keys that prove ownership of your crypto. Can be software (app), hardware (physical device), or paper.",
        "example": "MetaMask is a popular software wallet. Ledger is a hardware wallet.",
        "category": "Crypto"
    },
    "DeFi": {
        "short": "Financial services without banks",
        "long": "Decentralized Finance uses blockchain for lending, borrowing, trading without traditional intermediaries. Can earn interest on crypto holdings.",
        "example": "Deposit crypto in a DeFi protocol and earn interest, no bank needed.",
        "category": "Crypto"
    },
    "HODL": {
        "short": "Hold on for dear life",
        "long": "Crypto slang (originated from a typo of 'hold') meaning to hold your crypto through volatility instead of panic selling. Long-term mindset.",
        "example": "Bitcoin drops 50%? HODL! Don't sell in fear.",
        "category": "Crypto"
    },
    "Market Cap (Crypto)": {
        "short": "Total value of a cryptocurrency",
        "long": "Crypto market cap = Current Price × Circulating Supply. Bitcoin has the largest market cap. Higher market cap usually means more established.",
        "example": "Bitcoin at $50K with 19M coins = ~$950B market cap.",
        "category": "Crypto"
    },
    "Gas Fees": {
        "short": "Cost to process transactions",
        "long": "On networks like Ethereum, you pay 'gas' to compensate miners/validators who process your transaction. Fees vary with network congestion.",
        "example": "Sending ETH might cost $5-50+ in gas fees depending on network traffic.",
        "category": "Crypto"
    },

    # Additional Important Terms
    "52-Week High/Low": {
        "short": "Highest/lowest price in past year",
        "long": "These metrics show the price range over the past year. Near 52-week high might mean momentum. Near 52-week low might be a bargain or trouble.",
        "example": "Stock at $95 with 52-week high of $100 and low of $60 - trading near top of range.",
        "category": "Valuation"
    },
    "After Hours Trading": {
        "short": "Trading outside market hours",
        "long": "Regular trading is 9:30am-4pm ET. After hours (4pm-8pm) and pre-market (4am-9:30am) have less liquidity and wider spreads.",
        "example": "Company reports earnings at 5pm. Stock moves in after-hours trading.",
        "category": "Trading"
    },
    "IPO": {
        "short": "When a company first sells stock",
        "long": "Initial Public Offering is when a private company first sells shares to the public. Often volatile early on. Some IPOs surge, others flop.",
        "example": "Facebook's 2012 IPO was one of the largest tech IPOs in history.",
        "category": "Market"
    },
    "Short Selling": {
        "short": "Betting a stock will fall",
        "long": "Borrowing shares to sell, hoping to buy them back cheaper later. Profit from falling prices. Risky - losses can be unlimited if stock rises.",
        "example": "Short at $100, buy back at $80 = $20 profit. If it rises to $150, you lose $50.",
        "category": "Trading"
    },
    "Compound Interest": {
        "short": "Earning interest on interest",
        "long": "When your investment gains generate their own gains. The snowball effect. Given time, even small regular investments grow significantly.",
        "example": "$10,000 at 10% annual return: Year 1 = $11,000, Year 10 = $25,937, Year 30 = $174,494.",
        "category": "Strategy"
    },
}


def get_glossary_term(term: str) -> dict:
    """Get a specific glossary term"""
    return GLOSSARY.get(term, None)


def get_all_terms() -> dict:
    """Get all glossary terms"""
    return GLOSSARY


def get_terms_by_category(category: str) -> dict:
    """Get all terms in a category"""
    return {k: v for k, v in GLOSSARY.items() if v.get('category') == category}


def get_categories() -> list:
    """Get all unique categories"""
    return sorted(list(set(term['category'] for term in GLOSSARY.values())))


def search_glossary(query: str) -> dict:
    """Search glossary terms"""
    query = query.lower()
    results = {}
    for term, data in GLOSSARY.items():
        if (query in term.lower() or
            query in data['short'].lower() or
            query in data['long'].lower()):
            results[term] = data
    return results
