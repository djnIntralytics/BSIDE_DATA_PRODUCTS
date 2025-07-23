import random
import pandas as pd
from datetime import datetime, timedelta

# Function to generate random expiration date
def random_expiration_date():
    return datetime.now() + timedelta(days=random.randint(20, 365))

# Function to generate synthetic option data
def generate_synthetic_data(num_rows=400):
    tickers = ['AAPL', 'MSFT', 'TSLA', 'AMZN', 'NVDA', 'GOOGL', 'SPY', 'QQQ', 'VTI', 'VXX']
    option_types = ['Call', 'Put']
    data = []
    
    for _ in range(num_rows):
        ticker = random.choice(tickers)
        strike_price = round(random.uniform(100, 2000), 2)
        current_price = round(random.uniform(100, 2000), 2)
        implied_volatility = round(random.uniform(0.10, 0.50), 2)
        delta = round(random.uniform(0.30, 0.70), 2)
        gamma = round(random.uniform(0.05, 0.20), 2)
        theta = round(random.uniform(-0.05, -0.02), 2)
        vega = round(random.uniform(0.10, 0.30), 2)
        rho = round(random.uniform(0.05, 0.15), 2)
        open_interest = random.randint(500, 3000)
        bid_ask_spread = round(random.uniform(0.10, 1.00), 2)
        option_type = random.choice(option_types)
        premium = round(random.uniform(2.50, 50.00), 2)
        notional_value = round(strike_price * 100, 2)
        expiration_date = random_expiration_date()
        time_to_expiration = (expiration_date - datetime.now()).days
        
        data.append([ticker, strike_price, expiration_date.strftime('%Y-%m-%d'), current_price, implied_volatility, 
                     delta, gamma, theta, vega, rho, open_interest, bid_ask_spread, option_type, premium, 
                     notional_value, time_to_expiration])
    
    # Create DataFrame
    columns = ['Ticker Symbol', 'Strike Price', 'Expiration Date', 'Current Price', 'Implied Volatility',
               'Delta', 'Gamma', 'Theta', 'Vega', 'Rho', 'Open Interest', 'Bid-Ask Spread', 'Option Type', 
               'Premium', 'Notional Value', 'Time to Expiration (Days)']
    df = pd.DataFrame(data, columns=columns)
    
    return df

# Generate 400 rows of synthetic option data
synthetic_data = generate_synthetic_data(400)

# Save to CSV
synthetic_data.to_csv("synthetic_options_data.csv", index=False)

# Show a sample of the data
print(synthetic_data.head())
