# Labor Law suits filed, by year: de-duplicated (19 December 2026)

Source: UniCourt, a paid index of New York court records. This is the series the report uses. The earlier record counts in filings-by-year-region.csv include repeat copies.

## Why repeat copies matter
UniCourt keeps up to two copies of each case:
- the **e-filing copy** from NYSCEF (court name like "KINGS COUNTY SUPREME COURT"; UniCourt files it under "Labor and Employment"), and
- the **calendar copy** from the court's eCourts system (court name like "KINGS SUPREME COURT", case type "TORT-OTHER NEGLIGENCE-LABOR LAW"; filed under "Personal Injury and Torts").
The word COUNTY in the source court name separates the two exactly: the two counts add up to the total in every year. Calendar copies are all from the five city counties, and they pile up in the later years (296 in 2019, 1,526 in 2023). Left in, they would overstate the 2023 peak.

## Method
1. For each filing year 2016 to 2026, statewide and five city counties: we counted e-filing copies and calendar copies. Query: case type contains LABOR LAW and TORTS, NY Supreme Courts (counts.py).
2. For each year we took 5 random result pages of calendar copies (about 50 records) and looked up each index number. A copy counts as a duplicate when the same index number in the same court also has another Labor Law tort record (overlap.py). The share with a twin ranged from 20/42 (2016) to 49/50 (2025).
3. Unique cases = e-filing copies + calendar copies × (1 − twin share). The low/high columns are 95% binomial ranges on the twin share.
4. We also checked whether the e-filing copies have duplicates of their own: 0 of 120 sampled (2019, 2023, 2025; nydup.py).

## Result (unique cases, statewide)
2016 1,504 · 2017 1,654 · 2018 2,054 · 2019 2,373 · 2020 2,543 · 2021 2,883 · 2022 3,319 · 2023 4,060 · 2024 2,783 · 2025 2,322 · 2026 (to 18 Dec) 2,362.
Five city counties: 2019 1,974 · 2023 3,559 (+80%) · 2024 2,308 (−35% from 2023).

## Limits that remain
- "LABOR LAW" is the case type chosen at filing. It covers §200, §240(1) and §241(6) together, and it misses any scaffold case filed under a general negligence type.
- In 2016 to 2018 counties were still moving to e-filing.
- The court system does not publish Labor Law filing counts. Its annual reports break Supreme civil filings down only into broad tort groups, so there is no official number to check this series against. Getting one would take a data request to the Office of Court Administration.
- The twin shares come from samples of about 50 records per year, so each total is ±1 to 2%.

Files: labor-law-filings-deduplicated.csv (the series); raw-counts-by-source.json; the twin sample itself is withheld because it lists case index numbers; scripts counts.py, overlap.py, nydup.py (they need your own UniCourt account and client module, which are not included).

## How many of these cases mention § 240
section-240-mentions-dart.csv counts the e-filed Labor Law tort cases whose filed papers contain "240" or "240(1)", using UniCourt's document search. From 2018 on, 79 to 98% of cases have searchable documents. Of those, 76 to 92% mention 240, and 61 to 76% write "240(1)". 2016 and 2017 have few documents. A mention is a lower bound: a case filed recently has fewer papers on file yet. "240" alone can also catch a street address, so the "240(1)" column is the strict measure.
