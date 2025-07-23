import yfinance as yf
import pandas as pd
import numpy as np

tickers = {
    'SP500': '^GSPC',
    'NASDAQ': '^IXIC',
    'NYSE': '^NYA',
    'NMS':	'^IXIC',
'NGM':	'^IXIC',
'NCM':	'^IXIC',
'NYQ':	'^NYA',
'ASE':	'^XAX',
'PCX': '^GSPC'

    
}

market_returns = []

for name, symbol in tickers.items():
    #df = yf.download(symbol, start="2025-01-01", end="2025-07-21")[['Adj Close']]
    df = yf.download(symbol, start="2025-01-01", end="2025-07-21")
    print(df.columns)
    df = df.rename(columns={'Close': 'CLOSE_PRICE'})
    df['CLOSE_DATE'] = df.index
    df['MARKET_RETURN'] = np.log(df['CLOSE_PRICE'] / df['CLOSE_PRICE'].shift(1)) * 100
    df['INDEX'] = name
    df = df.dropna().reset_index(drop=True)
    market_returns.append(df)

# Combine into one DataFrame
result_df = pd.concat(market_returns)

# Save to CSV (optional)
result_df.to_csv("market_returns_all_indices.csv", index=False)

print(result_df.head())
