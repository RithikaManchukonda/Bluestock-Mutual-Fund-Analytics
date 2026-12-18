
from pathlib import Path
import pandas as pd

RAW_DIR = Path(__file__).resolve().parent / "data" / "raw"

for file_path in sorted(RAW_DIR.glob("live_nav_*.csv")):
    df = pd.read_csv(file_path)

    print("\n" + "=" * 55)
    print("FILE:", file_path.name)
    print("AMFI CODE:", df["amfi_code"].iloc[0])
    print("ROWS:", len(df))
    print("DATE RANGE:", df["date"].min(), "to", df["date"].max())
    print("MISSING VALUES:")
    print(df.isna().sum())
    print("DUPLICATE DATES:", df["date"].duplicated().sum())
    print("INVALID NAV VALUES:", (df["nav"] <= 0).sum())
