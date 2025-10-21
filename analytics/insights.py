import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
GOLD = BASE / 'data' / 'gold' / 'dados_gold.parquet'
OUT = BASE / 'data' / 'gold'

def run():
    print('Reading gold file:', GOLD)
    df = pd.read_parquet(GOLD)
    # Dia mais quente de 2024 em João Pessoa
    jp = df[df['estado']=='PB']
    # For sample we will filter by station_name presence via joining original, but here we use sample logic
    # Convert to simpler
    if 'temp_max_media' in df.columns:
        # Day hottest in João Pessoa (approx): pick max temp across dates for estado PB
        hottest = jp.sort_values('temp_max_media', ascending=False).head(1)
        print('Hottest day in PB (sample):')
        print(hottest.to_string(index=False))
    # Day most rainy in Patos (Patos is also in PB). We'll filter by precip_total
    patos = df[(df['estado']=='PB')]
    if 'precip_total' in df.columns:
        rainiest = patos.sort_values('precip_total', ascending=False).head(1)
        print('Rainiest day in PB (sample):')
        print(rainiest.to_string(index=False))
    # Simple bar chart: average max temp per estado
    avg = df.groupby('estado')['temp_max_media'].mean().sort_values()
    plt.figure(figsize=(6,3))
    avg.plot(kind='bar')
    plt.title('Average Max Temp by Estado (sample)')
    plt.tight_layout()
    out_file = OUT / 'insight_avg_temp_estado.png'
    plt.savefig(out_file)
    print('Saved chart to', out_file)

if __name__ == '__main__':
    run()
