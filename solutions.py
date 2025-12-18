import pandas as pd
import os

def get_monthly_data(df):
    
    monthly = df.set_index('date').resample('ME').agg({
        'open': 'first',
        'high': 'max',
        'low': 'min',
        'close': 'last'
    })

    
    monthly['SMA_10'] = monthly['close'].rolling(window=10).mean()
    monthly['SMA_20'] = monthly['close'].rolling(window=20).mean()
    monthly['EMA_10'] = monthly['close'].ewm(span=10, adjust=False).mean()
    monthly['EMA_20'] = monthly['close'].ewm(span=20, adjust=False).mean()

    return monthly

def process_and_save(input_file):
    df = pd.read_csv(input_file, parse_dates=['date'], dayfirst=True)
    
    output_dir = 'output_files'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    
    grouped = df.groupby('ticker')

    print(f"Processing {len(grouped)} tickers...")

    for ticker, data in grouped:
       
        processed_df = get_monthly_data(data)
        
        final_df = processed_df.reset_index()
        
        file_path = f"{output_dir}/result_{ticker}.csv"
        final_df.to_csv(file_path, index=False)
        print(f"Created: {file_path}")

if __name__ == "__main__":
    process_and_save('input_data.csv')