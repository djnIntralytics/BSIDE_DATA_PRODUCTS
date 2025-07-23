import yfinance as yf
import pandas as pd

# List of NASDAQ symbols (replace these with the symbols you want)
symbols = ['AAPL', 'TSLA', 'GOOG', 'AMZN', 'MSFT']  # Add or modify symbols as needed

symbolTop100 = [ "AAPL",
"MSFT",
"AMZN",
"TSLA",
"NVDA",
"GOOGL",
"GOOG",
"FB",
"PYPL",
"AMD",
"INTC",
"NFLX",
"QCOM",
"BA",
"JPM",
"WMT",
"VZ",
"BAC",
"KO",
"DIS",
"T",
"MCD",
"V",
"PFE",
"CSCO",
"GE",
"LLY",
"NKE",
"ABBV",
"WBA",
"MS",
"BABA",
"CVS",
"ORCL",
"ADBE",
"UPS",
"XOM",
"C",
"TMO",
"AMT",
"TGT",
"GILD",
"COP",
"MRO",
"AIG",
"LMT",
"ISRG",
"CAT",
"F",
"MRK",
"LRCX",
"WDC",
"EXC",
"SHW",
"VLO",
"SPG",
"ZTS",
"BMY",
"DHR",
"WFC",
"ADM",
"FDX",
"MDT",
"CLX",
"STZ",
"CRWD",
"NVTA",
"AXP",
"FISV",
"PEP",
"PYPL",
"TFX",
"SBUX",
"AMZN",
"GOOGL",
"LULU",
"FIS",
"CCL",
"UPS",
"VRTX",
"OXY",
"KO",
"CSX",
"MCK",
"YUM",
"DUK",
"ROKU",
"FSLY",
"PDD",
"EXPE",
"FTNT",
"JD",
"RDS.A",
"REGN",
"SQ",
"VZ",
"NEM",
"LYFT",
"TGT",
"CRM"
]

# Create an empty DataFrame to store all stock data
all_data = pd.DataFrame()

# Fetch historical data for each symbol
for symbol in symbolTop100:

    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="90d")  # Fetch the last 30 days of data
        hist['Symbol'] = symbol  # Add a column for the symbol to keep track of which stock it is
        long_name = ticker.info.get('longName', 'N/A')
        market_cap = ticker.info.get('marketCap', 'N/A')
        fifty_two_week_high = ticker.info.get('fiftyTwoWeekHigh', 'N/A')
        fifty_two_week_low = ticker.info.get('fiftyTwoWeekLow', 'N/A')
        PEration = ticker.info.get('forwardPE', 'N/A')  # Forward P/E ratio
        volume = ticker.info.get('volume', 'N/A')  # Volume of shares traded
    
    # Add additional data to the historical data DataFrame
        hist['Symbol'] = symbol
        hist['LongName'] = long_name
        hist['MarketCap'] = market_cap
        hist['FiftyTwoWeekHigh'] = fifty_two_week_high
        hist['FiftyTwoWeekLow'] = fifty_two_week_low
        hist['ForwardPE'] = PEration  # Forward P/E ratio   
        hist['Volume'] = volume  # Volume of shares traded
        hist['Return'] = hist['Close'].pct_change()  # Calculate daily returns
        hist['NetChange'] = hist['Close'].diff()  # Calculate daily net change in price
                # Only keep the relevant columns
        hist = hist[['Symbol', 'Close', 'LongName', 'MarketCap', 'FiftyTwoWeekHigh','FiftyTwoWeekLow', 'ForwardPE', 'Volume', 'Return', 'NetChange']]
    
        all_data = pd.concat([all_data, hist[['Symbol', 'Close','LongName','MarketCap','FiftyTwoWeekHigh','FiftyTwoWeekLow','ForwardPE','Volume', 'Return', 'NetChange']]], axis=0)  # Concatenate the data


        
    except Exception as e:
        print(f"Error fetching data for {symbol}: {e}")
        continue

# Save the data to a CSV file
all_data.to_csv('EQ_closing_prices_60_days.csv', index=True)

# Output the first few rows to check the result
print(all_data.head())
