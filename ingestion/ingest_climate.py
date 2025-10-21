import pandas as pd
from pathlib import Path
import os

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / 'data' / 'raw' / 'clima_2024_sample.csv'
BRONZE_DIR = BASE / 'data' / 'bronze'
BRONZE_DIR.mkdir(parents=True, exist_ok=True)

def run():
    print('Reading raw CSV:', RAW)
    df = pd.read_csv(RAW, parse_dates=['date'])
    # Basic normalization of separators/encoding already managed in CSV
    out = BRONZE_DIR / 'dados_bronze.parquet'
    df.to_parquet(out, index=False)
    print('Saved bronze file to', out)

if __name__ == '__main__':
    run()
