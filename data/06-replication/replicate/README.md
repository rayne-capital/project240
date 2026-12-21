# Replication guide: re-pull every dataset Project 240 uses

Tested 24 November 2026. The public-data figures below each trace to one query. Each query link runs live, so results can differ slightly from the stored copy as agencies revise their data.

## Quick start

```
python3 data/06-replication/replicate/replicate.py            # re-runs the keyless queries and compares with stored copies
CENSUS_KEY=yourkey python3 data/06-replication/replicate/replicate.py   # adds the Census API tables
python3 data/06-replication/replicate/replicate.py --offline  # checks the stored files only
```

Run it from the repository root or any folder; it finds the stored copies in data/. The Labor Law text check needs nysenate.gov, which refuses some automated requests (HTTP 403); open the link by hand if it does. The script uses only the Python standard library. It prints PASS or FAIL per check and the differences, if any.

## What was tested, and how

The queries were run on 24 November 2026 from an ordinary web browser. replicate.py runs the same queries; its comparison logic was tested against those browser results and passed for all six checks. Status per query:

| Query | Result on 24 Nov 2026 | Note |
|---|---|---|
| [Q-wcb-accident-year](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28accident_date%29+as+yr%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29+AND+accident_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+accident_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr&%24order=yr&%24limit=5000) | pass | Every annual row equals data/01-government-data/wcb-claims/wcb-comparison.csv. Sum 2009-2024 = 28,079. |
| [Q-wcb-assembly-year](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29+AND+assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr&%24order=yr&%24limit=5000) | pass | Every annual row equals data/01-government-data/wcb-claims/wcb-comparison.csv. Sum 2009-2024 = 27,979. |
| [Q-wcb-missing-cause](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+case%28wcio_cause_of_injury_code+IS+NULL%2C+%27missing%27%2C+true%2C+%27coded%27%29+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27+AND+industry_code%3D%2723%27&%24group=yr%2C+k&%24order=yr&%24limit=5000) | pass | Every annual row equals data/01-government-data/wcb-claims/wcb-comparison.csv. |
| [Q-wcb-lawyer-falls](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+atty_rep_ind+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27+AND+industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29&%24group=yr%2C+k&%24order=yr&%24limit=5000) | pass | Lawyer-represented share of construction fall claims by assembly year: 2009 98.3%, 2015 50.7%, 2019 51.6%, 2023 65.8%, 2024 60.0%. |
| [Q-wcb-lawyer-all](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+atty_rep_ind+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr%2C+k&%24order=yr&%24limit=5000) | pass | Rows saved in results/wcb-2026-11-24.json. |
| [Q-wcb-uef-by-industry](https://data.ny.gov/resource/jshw-gkgu.json?%24select=industry_code%2C+count%28%2A%29+as+n&%24where=accident_date%3E%3D%272015-01-01T00%3A00%3A00%27+AND+carrier_name+in%28%27UNINSURED+EMPLOYERS+FUND+TPA%27%2C%27UNINSURED+EMPLOYERS+FUND%27%29&%24group=industry_code&%24order=n+DESC&%24limit=5000) | pass | UEF counts by NAICS sector equal data/01-government-data/economics-wcb-acs-qcew/wcb-uef-by-industry-2015on.csv (construction 932). |
| [Q-wcb-uef-construction-by-district](https://data.ny.gov/resource/jshw-gkgu.json?%24select=district_name%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+accident_date%3E%3D%272015-01-01T00%3A00%3A00%27+AND+carrier_name+in%28%27UNINSURED+EMPLOYERS+FUND+TPA%27%2C%27UNINSURED+EMPLOYERS+FUND%27%29&%24group=district_name&%24order=n+DESC&%24limit=5000) | pass | NYC 607, Long Island 60, Albany 39, Syracuse 15, Binghamton 9, Rochester 8, Buffalo 7, Virtual only 187: equal to data/01-government-data/economics-wcb-acs-qcew/wcb-uef-construction-by-district-2015on.csv. |
| [Q-wcb-carrier-type-construction](https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28accident_date%29+as+yr%2C+carrier_type+as+k%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+accident_date%3E%3D%272015-01-01T00%3A00%3A00%27&%24group=yr%2C+k&%24order=yr&%24limit=5000) | pass (ran; not compared row by row) | Stored file is data/01-government-data/economics-wcb-acs-qcew/wcb-construction-carrier-type-by-accident-year.csv; 2025-2026 are incomplete because UEF assignment lags. |
| [Q-acs-c24070-ny-2023](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/1YRData/acsdt1y2023-c24070.dat) | pass | NY (0400000US36) E003 539,292; E017 379,010; E031 51,591; E045 13,238; E059 34,014; E073 61,439. Equal to data/01-government-data/economics-wcb-acs-qcew/acs.json. No key needed. |
| [Q-acs-b24010-nyc](https://api.census.gov/data/2023/acs/acs1?get=group(B24010)&for=place:51000&in=state:36) | pass | B24010_117E 144,521 + B24010_268E 5,108 = 149,629 construction and extraction workers in NYC. Matches the figure in the report. Raw: results/results-20261124T213233Z.json. |
| [Q-acs-b24010i-nyc](https://api.census.gov/data/2023/acs/acs1?get=group(B24010I)&for=place:51000&in=state:36) | pass | B24010I_032E 75,638 + B24010I_068E 2,497 = 78,135 Hispanic or Latino; 78,135 / 149,629 = 52.2%. Matches the figure in the report. Raw: results/results-20261124T213233Z.json. |
| [Q-pums-ny-23-2023](https://api.census.gov/data/2023/acs/acs1/pums?get=PWGTP,HISP,PUMA,ESR&for=state:36&NAICSP=23) | pass for statewide shares | Weighted Hispanic share of employed NY residents in construction (NAICSP 23, ESR 1-2): 2009 23.0%, 2021 28.5%, 2023 29.1%, 2024 30.6%. The 2009 and 2024 values match the figure in the report. The NYC-only 45.5% (2023) needs a PUMA filter and was not re-run. Raw: results/results-20261124T213233Z.json. |
| [Q-qcew-23-2023](https://data.bls.gov/cew/data/api/2023/a/industry/23.csv) | pass | NY private construction 2023 annual average employment 390,434; wages $33.25 billion; 53,799 establishments. Matches data/01-government-data/economics-wcb-acs-qcew/qcew.txt. BLS Public Data API series ENU3600010523 also answered (monthly 2023 values). Raw: results/results-20261124T213233Z.json. |
| [Q-cfoi-rates-2023](https://www.bls.gov/iif/state-data/fatal-injury-rates-by-state-and-industry-2023.htm) | pass (saved copy of the BLS table) | BLS 'Fatal injury rates by state and industry, 2023' table, fetched from bls.gov on 24 November 2026 (copy in results/bls-cfoi-rates-2023.htm). Construction column: New York 10.4, Illinois 9.8, New Jersey 7.0, Pennsylvania 7.9 per 100,000 FTE. Matches the figure in the report. The 2024 table is also published: NY 8.9, IL 8.4, NJ 6.1, PA 11.9 (results/bls-cfoi-rates-2024.htm). bls.gov refuses some automated requests (403). |
| [Q-senate-bills](https://legislation.nysenate.gov/api/3/bills/search?term=%22section+240%22+AND+%22labor+law%22&limit=100&key=YOUR_KEY) | not run: API needs a free key | Use the bill pages instead (no key). The bill count was not re-run. |
| [Q-senate-s707](https://www.nysenate.gov/legislation/bills/2019/S707) | pass | Page read: sponsor Gallivan; adds CPLR 1414; status 'In Senate Committee Judiciary Committee'; prior versions S4037, S6816, S111, S543, S2795; later S1703. |
| [Q-lab240-text](https://www.nysenate.gov/legislation/laws/LAB/240) | pass | Most recent revision 2014-09-22. Subdivision 1 text equals the current text in data/03-legal-history/statute-versions/statutory-versions.json, whitespace aside. |

The Census API and BLS figures were re-pulled on 24 November 2026 with our own Census and BLS keys (raw output in `results/results-20261124T213233Z.json`). Everything matched the stored values. Two notes:

- **BLS CFOI rate table:** bls.gov refuses some automated requests, so a copy of the official table is saved here (`results/bls-cfoi-rates-2023.htm`). Its construction column gives NY 10.4, IL 9.8, NJ 7.0, PA 7.9, matching the text. The 2024 table is now published too (NY 8.9, IL 8.4, NJ 6.1, PA 11.9).
- The NYC-only PUMS share (45.5% in 2023) needs a PUMA filter and was not re-run. The statewide shares (23.0% in 2009, 30.6% in 2024) match.

## Datasets

### Assembled Workers' Compensation Claims: Beginning 2000
- Publisher: NYS Workers' Compensation Board, on data.ny.gov
- Access: Socrata SODA (open, no key; an app token only raises rate limits)
- Home: https://data.ny.gov/d/jshw-gkgu
- What it is: One row per assembled compensation claim, with industry, injury cause (WCIO codes), accident and assembly dates, whether a lawyer represented the claimant, and whether the claim was contested.
- What it is not: It does not record lawsuits, fault, § 240 violations, verdicts, settlements, ethnicity or immigration status.
- Definition, construction: industry_code = '23' (NAICS sector 23)
- Definition, four injury causes: WCIO 25 fall from different level, 26 fall from ladder or scaffold, 28 fall into opening, 75 struck by falling or flying object

**Q-wcb-accident-year**: Construction claims, four causes, by accident year

- Run it: <https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28accident_date%29+as+yr%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29+AND+accident_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+accident_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr&%24order=yr&%24limit=5000>
- Stored copy: data/01-government-data/wcb-claims/wcb-comparison.csv (wcb_accident_four_codes)
- Last tested: 2026-11-24 (pass)

**Q-wcb-assembly-year**: Construction claims, four causes, by assembly year

- Run it: <https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+count%28%2A%29+as+n&%24where=industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29+AND+assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr&%24order=yr&%24limit=5000>
- Stored copy: data/01-government-data/wcb-claims/wcb-comparison.csv (wcb_assembly_four_codes)
- Last tested: 2026-11-24 (pass)

**Q-wcb-missing-cause**: Construction claims with and without a recorded cause, by assembly year

- Run it: <https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+case%28wcio_cause_of_injury_code+IS+NULL%2C+%27missing%27%2C+true%2C+%27coded%27%29+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27+AND+industry_code%3D%2723%27&%24group=yr%2C+k&%24order=yr&%24limit=5000>
- Stored copy: data/01-government-data/wcb-claims/wcb-comparison.csv (wcb_assembly_missing_cause)
- Last tested: 2026-11-24 (pass)

**Q-wcb-lawyer-falls**: Construction fall claims by lawyer representation, by assembly year

- Run it: <https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+atty_rep_ind+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27+AND+industry_code%3D%2723%27+AND+wcio_cause_of_injury_code+in%28%2725%27%2C%2726%27%2C%2728%27%2C%2775%27%29&%24group=yr%2C+k&%24order=yr&%24limit=5000>
- Stored copy: results/wcb-2026-11-24.json
- Last tested: 2026-11-24 (pass)

**Q-wcb-lawyer-all**: All-industry claims by lawyer representation, by assembly year

- Run it: <https://data.ny.gov/resource/jshw-gkgu.json?%24select=date_extract_y%28assembly_date%29+as+yr%2C+atty_rep_ind+as+k%2C+count%28%2A%29+as+n&%24where=assembly_date+%3E%3D+%272009-01-01T00%3A00%3A00%27+AND+assembly_date+%3C+%272025-01-01T00%3A00%3A00%27&%24group=yr%2C+k&%24order=yr&%24limit=5000>
- Stored copy: results/wcb-2026-11-24.json
- Last tested: 2026-11-24 (pass)

### Census of Fatal Occupational Injuries (CFOI)
- Publisher: U.S. Bureau of Labor Statistics
- Access: Published tables and flat files (download.bls.gov/pub/time.series/fw); the BLS Public Data API v2 serves the same series
- Home: https://www.bls.gov/iif/fatal-injuries-tables.htm
- What it is: Counts and rates of fatal work injuries by state, industry and event.
- What it is not: State rates cannot isolate the effect of any one law.

**Q-cfoi-rates-2023**: Fatal injury rates by state and industry, 2023

- Run it: <https://www.bls.gov/iif/state-data/fatal-injury-rates-by-state-and-industry-2023.htm>
- Stored copy: results/bls-cfoi-rates-2023.htm
- Last tested: 2026-11-24 (pass; bls.gov refuses some automated requests)

### Quarterly Census of Employment and Wages (QCEW)
- Publisher: U.S. Bureau of Labor Statistics
- Access: QCEW Open Data (CSV slices, no key)
- Home: https://www.bls.gov/cew/
- What it is: Employment and wages by industry and place of work, from unemployment-insurance filings.
- What it is not: It misses off-the-books work by design.

**Q-qcew-23-2023**: Construction (NAICS 23), all areas, 2023 annual

- Run it: <https://data.bls.gov/cew/data/api/2023/a/industry/23.csv>
- Stored copy: results/results-20261124T213233Z.json
- Last tested: 2026-11-24 (pass; bls.gov refuses some automated requests)

### American Community Survey 1-year tables B24010 and B24010I
- Publisher: U.S. Census Bureau
- Access: Census Data API (key optional for light use)
- Home: https://data.census.gov/
- What it is: Employed residents by detailed occupation (B24010) and the same for Hispanic or Latino residents (B24010I).
- What it is not: Counts people where they live, not where they work, and by occupation in any industry.

**Q-acs-b24010-nyc**: B24010, New York City, 2023

- Run it: <https://api.census.gov/data/2023/acs/acs1?get=group(B24010)&for=place:51000&in=state:36>
- Stored copy: results/results-20261124T213233Z.json
- Last tested: 2026-11-24 (pass; needs a free Census API key)

**Q-acs-b24010i-nyc**: B24010I, New York City, 2023

- Run it: <https://api.census.gov/data/2023/acs/acs1?get=group(B24010I)&for=place:51000&in=state:36>
- Stored copy: results/results-20261124T213233Z.json
- Last tested: 2026-11-24 (pass; needs a free Census API key)

### ACS Public Use Microdata Sample (PUMS)
- Publisher: U.S. Census Bureau
- Access: Census Data API, PUMS endpoints
- Home: https://www.census.gov/programs-surveys/acs/microdata.html
- What it is: Person records with industry (NAICSP), Hispanic origin (HISP), weights and replicate weights for margins of error.
- What it is not: No standard 1-year release for 2020.

**Q-pums-ny-23-2023**: New York residents in construction (NAICSP 23), 2023, with weights

- Run it: <https://api.census.gov/data/2023/acs/acs1/pums?get=PWGTP,HISP,PUMA,ESR&for=state:36&NAICSP=23>
- Stored copy: data/01-government-data/wcb-acs-site-figures/acs-residence.csv
- Last tested: 2026-11-24 (pass; needs a free Census API key)

### Open Legislation API
- Publisher: New York State Senate
- Access: REST API v3 (free key required; no key is included here)
- Home: https://legislation.nysenate.gov/
- What it is: Bill text, sponsors, committee actions and votes for both houses since 2009.
- What it is not: Assembly committee actions should be confirmed on nyassembly.gov.

**Q-senate-bills**: Bills amending Labor Law § 240, by session

- Run it: <https://legislation.nysenate.gov/api/3/bills/search?term=%22section+240%22+AND+%22labor+law%22&limit=100&key=YOUR_KEY>
- Stored copy: data/03-legal-history/legislature-bills/bills-merged.csv
- Last tested: 2026-11-24 (not run: API needs a free key)

**Q-senate-s707**: Example bill page: S707 (2019-20)

- Run it: <https://www.nysenate.gov/legislation/bills/2019/S707>
- Stored copy: -
- Last tested: 2026-11-24 (pass)

## Worked example: the 28,079 figure

1. Open Q-wcb-accident-year. The browser shows JSON, one row per accident year from 2009 to 2024.
2. Add the 16 values of n. On 24 November 2026 they summed to 28,079, matching data/01-government-data/wcb-claims/wcb-comparison.csv row for row.
3. The same query by assembly year (Q-wcb-assembly-year) sums to 27,979. 
4. Caveats: the WCB changed what it assembles in 2014, so 2009-2013 counts are not comparable with later years (Q-wcb-missing-cause shows the share of construction claims with no injury cause falling from 84% in 2009 to under 3% from 2014). These are compensation claims, not lawsuits.

## SODA tips

- `$select`, `$where`, `$group`, `$order` and `$limit` are SoQL clauses; URL-encode them. No key is needed; an app token only raises rate limits.
- Add `$limit=5000` or the API returns only 1,000 rows.
- Date fields are floating timestamps: compare with `'2015-01-01T00:00:00'`.
- Uninsured Employers Fund claims: `carrier_name in('UNINSURED EMPLOYERS FUND TPA','UNINSURED EMPLOYERS FUND')`. Recent years are incomplete because UEF assignment lags.