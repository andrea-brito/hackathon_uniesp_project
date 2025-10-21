import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SILVER = BASE / 'data' / 'silver' / 'dados_silver.parquet'
GOLD_DIR = BASE / 'data' / 'gold'
GOLD_DIR.mkdir(parents=True, exist_ok=True)

def run():
    print('Reading silver file:', SILVER)
    df = pd.read_parquet(SILVER)
    df['date_only'] = pd.to_datetime(df['date']).dt.date
    # Aggregations per city and date
    agg = df.groupby(['city','estado','date_only']).agg(
        temp_max_media = ('temp_max','mean'),
        temp_min_media = ('temp_min','mean'),
        precip_total = ('precipitation','sum')
    ).reset_index()
    out = GOLD_DIR / 'dados_gold.parquet'
    agg.to_parquet(out, index=False)
    print('Saved gold file to', out)

if __name__ == '__main__':
    run()
