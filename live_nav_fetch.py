
from pathlib import Path
import requests
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
RAW_DIR = PROJECT_DIR / "data" / "raw"

# These are the six codes from the capstone fund master.
FUNDS = {
    "HDFC_Top_100": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for fund_name, scheme_code in FUNDS.items():
        url = f"https://api.mfapi.in/mf/{scheme_code}"

        print("\nDownloading:", fund_name)
        print("Scheme code:", scheme_code)

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            result = response.json()
            meta = result.get("meta", {})
            nav_data = result.get("data", [])

            print("Actual scheme name:", meta.get("scheme_name"))

            if not nav_data:
                print("No NAV data found. Skipping.")
                continue

            df = pd.DataFrame(nav_data)
            df["amfi_code"] = scheme_code

            df = df[["amfi_code", "date", "nav"]]

            output_file = RAW_DIR / f"live_nav_{scheme_code}.csv"
            df.to_csv(output_file, index=False)

            print("Rows downloaded:", len(df))
            print("Saved to:", output_file)

        except Exception as error:
            print("Download failed:", error)

    print("\nNAV download process completed.")

if __name__ == "__main__":
    main()
