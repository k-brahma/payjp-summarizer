import pandas as pd
from pathlib import Path

data_dir = Path(__file__).parent / "data"
results_dir = Path(__file__).parent / "results"
results_dir.mkdir(exist_ok=True)

results = []

for csv_file in sorted(data_dir.glob("*.csv")):
    df = pd.read_csv(csv_file, encoding='shift-jis')
    amount_sum = df['amount'].sum()
    fee_sum = df['fee'].sum()
    commission = 250
    transfer = amount_sum - fee_sum - commission

    results.append({
        'filename': csv_file.name,
        'amount': amount_sum,
        'fee': fee_sum,
        'commission': commission,
        'transfer': transfer
    })

summary_df = pd.DataFrame(results)
summary_df.to_csv(results_dir / "summary_shift_jis.csv", index=False, encoding='shift-jis')
summary_df.to_csv(results_dir / "summary_utf8.csv", index=False, encoding='utf-8')
print(summary_df.to_string(index=False))
