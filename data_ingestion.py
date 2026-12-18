
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in: {RAW_DIR}")
        return

    print(f"Found {len(csv_files)} CSV files.")

    for file_path in csv_files:
        print("\n" + "=" * 70)
        print(f"FILE: {file_path.name}")

        try:
            df = pd.read_csv(file_path)

            print("Shape:", df.shape)
            print("\nColumns:", df.columns.tolist())
            print("\nData types:\n", df.dtypes)
            print("\nFirst 5 rows:\n", df.head())
            print("\nMissing values:\n", df.isna().sum())

        except Exception as error:
            print(f"Could not read {file_path.name}: {error}")

if __name__ == "__main__":
    main()
