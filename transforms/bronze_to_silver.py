import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
BRONZE = BASE / 'data' / 'bronze' / 'dados_bronze.parquet'
SILVER_DIR = BASE / 'data' / 'silver'
SILVER_DIR.mkdir(parents=True, exist_ok=True)

def normalize_columns(df):
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(' ', '_')
                  .str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8')
    )
    return df

def run():
    print('Reading bronze file:', BRONZE)
    df = pd.read_parquet(BRONZE)
    df = normalize_columns(df)
    # Convert date to timezone-aware UTC then convert to America/Fortaleza (if needed)
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    # Example conversions
    for col in ['temp_max','temp_min','temp_max','temp_min','precipitation']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    # Drop rows missing critical fields
    df = df.dropna(subset=['date','temp_max','temp_min'])
    df = df.drop_duplicates(subset=['station_id','date'])
    out = SILVER_DIR / 'dados_silver.parquet'
    df.to_parquet(out, index=False)
    print('Saved silver file to', out)

if __name__ == '__main__':
    run()
