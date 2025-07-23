import random
import pandas as pd
from datetime import datetime, timedelta

# Function to generate random expiration date
def random_expiration_date():
    return datetime.now() + timedelta(days=random.randint(365, 365 * 15))  # Bonds maturing within 1 to 15 years

# Function to generate synthetic bond data
def generate_synthetic_data(num_rows=400):
    tickers = ['BND', 'AGG', 'LQD', 'VCIT', 'SHY', 'VCLT', 'HYG', 'TIP', 'TBT', 'IGIB', 'IWF', 'JNK', 'BNDX', 'SPAB', 'VCSH', 'FLOT', 'EMB', 'VWEHX', 'VTI']
    credit_ratings = ['AAA', 'AA', 'A', 'BBB', 'BB']
    coupon_frequencies = ['Semi-Annual', 'Annual']
    tax_status = ['Taxable', 'Tax-Exempt']
    data = []
    
    for _ in range(num_rows):
        ticker = random.choice(tickers)
        ranking = random.choice(credit_ratings)
        print(ranking)
        coupon_rate = round(random.uniform(0.01, 0.08), 3)
        face_value = 1000  # Standard for most bonds
        maturity_date = random_expiration_date()
        current_price = round(random.uniform(950, 1050), 2)
        ytm = round(random.uniform(0.01, 0.07), 3)
        duration = round(random.uniform(3, 15), 2)
        credit_rating = random.choice(credit_ratings)
        coupon_frequency = random.choice(coupon_frequencies)
        time_to_maturity = (maturity_date - datetime.now()).days // 365  # years to maturity
        tax = random.choice(tax_status)
        
        # Append the data for each bond
        data.append([ticker, ranking, coupon_rate, face_value, maturity_date.strftime('%Y-%m-%d'), current_price, ytm, duration, credit_rating, coupon_frequency, time_to_maturity, tax])

    # Create DataFrame
    columns = ['Ticker Symbol', 'Ranking','Coupon Rate', 'Face Value', 'Maturity Date', 'Current Price', 'Yield to Maturity', 'Duration', 'Credit Rating', 'Coupon Payment Frequency', 'Time to Maturity (Years)', 'Tax Status']
    df = pd.DataFrame(data, columns=columns)
    
    return df

# Generate 400 rows of synthetic bond data
synthetic_data = generate_synthetic_data(400)

# Save to CSV
synthetic_data.to_csv("synthetic_bond_data.csv", index=False)

# Show a sample of the data
print(synthetic_data.head())
