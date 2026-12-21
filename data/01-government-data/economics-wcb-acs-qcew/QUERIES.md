# How these files were made (2026-11-24)

All free, keyless public sources, pulled in an ordinary web browser.

## acs-vs-qcew-by-state.csv
- ACS: Census table-based summary files, table C24070 (industry by class of worker, civilian employed 16+, by place of RESIDENCE), 1-year, 2021-2024.
  URL pattern: https://www2.census.gov/programs-surveys/acs/summary_file/{YEAR}/table-based-SF/data/1YRData/acsdt1y{YEAR}-c24070.dat
  Columns used: E003 total construction; E017 employee of private company; E031 self-employed incorporated; E045 private not-for-profit; E059 government; E073 self-employed unincorporated + unpaid family. (acs.json holds the raw values in that order.)
- QCEW: BLS open data, https://data.bls.gov/cew/data/api/{YEAR}/a/industry/23.csv, private ownership (own_code 5), state rows (XX000) and US000; annual_avg_emplvl, total_annual_wages, annual_avg_estabs. (qcew.txt holds the raw values.)
- ratio_privwage_to_qcew = (E017 + E045) / QCEW private construction jobs.
- 2025: ACS file exists; QCEW 2025 is suppressed for many states, so 2025 is left out.

## wcb-*.csv
- NY WCB "Assembled Workers' Compensation Claims" (data.ny.gov jshw-gkgu), industry_code = '23' (construction), by accident year.
- carrier_type 5D ("SPECIAL FUND - UNKNOWN") is almost all the Uninsured Employers Fund (1,436 of 1,509 rows by carrier_name).
- UEF = carrier_name in ('UNINSURED EMPLOYERS FUND TPA','UNINSURED EMPLOYERS FUND').
- Example query: https://data.ny.gov/resource/jshw-gkgu.json?$select=industry_code,count(*) as n&$where=accident_date>='2015-01-01T00:00:00' AND carrier_name in('UNINSURED EMPLOYERS FUND TPA','UNINSURED EMPLOYERS FUND')&$group=industry_code
- Caveats: the dataset changes selection in 2014 (pre-2014 years are not comparable); UEF assignment lags, so 2025-2026 are incomplete; "VIRTUAL ONLY" district is mostly UEF-handled files and is excluded from district comparisons.
