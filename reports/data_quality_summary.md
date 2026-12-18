# Bluestock Fintech â€“ Day 1 Data Quality Summary



## 1. Data Ingestion

- Total CSV files detected: 16

- Total original datasets: 10

- Additional NAV files: 6

- All 16 CSV files were read successfully using Pandas.

- No CSV reading errors occurred.



## 2. Dataset Inspection

- Fund master: 40 rows

- NAV history: 46,000 rows

- AUM by fund house: 90 rows

- Monthly SIP inflows: 48 rows

- Category inflows: 144 rows

- Industry folio count: 21 rows

- Scheme performance: 40 rows

- Portfolio holdings: 322 rows

- Benchmark indices: 8,050 rows

- Investor transactions: 32,778 rows



## 3. Data Quality Observations

- Most supplied datasets showed no missing values.

- Monthly SIP inflows contains 12 missing values in yoy_growth_pct.

- Additional NAV files require scheme-code and scheme-name validation.



## 4. Tools Used

- Python

- Pandas

- NumPy

- VS Code

- PowerShell



## 5. Status

CSV ingestion and initial inspection completed.

NAV scheme validation identified code mismatches. Resolution is pending.

## 6. NAV Validation Results

- Six NAV files were checked.

- No missing values were found.

- No duplicate dates were found.

- Five files contain no invalid NAV values.

- One invalid NAV value (0.0) was found in live_nav_120503.csv on 2013-04-07.

- The original raw data has been preserved for further cleaning.



## 7. Pending Validation

- Verify that downloaded AMFI codes match the intended mutual fund schemes.

- Resolve scheme-code discrepancies before using the NAV data for analysis.

## 8. AMFI Scheme-Code Validation Results



The MFAPI API responded successfully and NAV data was downloaded for all six supplied scheme codes.



The actual scheme names returned by the API were compared with the expected schemes in the fund master.



- 125497: Returned SBI Small Cap Fund - Direct Growth, not HDFC Top 100.

- 119551: Returned Aditya Birla Sun Life Banking & PSU Debt Fund, not SBI Bluechip.

- 120503: Returned Axis ELSS Tax Saver Fund, not ICICI Bluechip.

- 118632: Returned Nippon India Large Cap Fund - Direct Growth. The fund master lists Regular Growth.

- 119092: Returned HDFC Money Market Fund, not Axis Bluechip.

- 120841: Returned Quant Mid Cap Fund, not Kotak Bluechip.



Five scheme codes do not match their expected fund names. One scheme name matches, but its plan differs.



All downloaded raw NAV files have been preserved. These mismatches must be resolved before using the downloaded NAV data for fund-specific analysis.


