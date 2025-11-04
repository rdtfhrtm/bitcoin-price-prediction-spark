import yfinance as yf
import pandas as pd
import os

def fetch_btc_data(start_date, raw_folder="../data/raw"):
    # Create folder 
    os.makedirs(raw_folder, exist_ok=True)
    
    # Download data
    btc = yf.download("BTC-USD", start=start_date)
    df = pd.DataFrame(btc).reset_index()
    
    # Flatten columns (
    df.columns = ['_'.join(map(str, col)).strip() if isinstance(col, tuple) else col for col in df.columns]
    
    # Save CSV and JSON
    csv_path = os.path.join(raw_folder, "btc_raw.csv")
    json_path = os.path.join(raw_folder, "btc_raw.json")
    df.to_csv(csv_path, index=False)
    df.to_json(json_path, orient='records', date_format='iso')
    
    print(f"Data saved: {csv_path} & {json_path} ({len(df)} rows)")
    return df

if __name__ == "__main__":
    fetch_btc_data("2023-01-01")