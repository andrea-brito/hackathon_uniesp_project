import os, subprocess, sys
BASE = os.path.dirname(os.path.dirname(__file__))
def run_cmd(cmd):
    print('\n>>>>', cmd)
    r = subprocess.run([sys.executable, '-u', cmd], cwd=BASE)
    if r.returncode != 0:
        raise SystemExit(r.returncode)
if __name__ == '__main__':
    run_cmd('ingestion/ingest_climate.py')
    run_cmd('transforms/bronze_to_silver.py')
    run_cmd('transforms/silver_to_gold.py')
    run_cmd('analytics/insights.py')
    print('\nPipeline finished successfully!')
