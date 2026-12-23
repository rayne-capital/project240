# Where the data behind "Our own research" lives

Sources marked *Our own research* or *A conclusion we drew* in the report are Project 240's own work. This map points each one to the data and method in this repository. Note numbers match `../sources/SOURCES.md`.

| Our own research | Notes | Data and method |
|---|---|---|
| Labor Law suits in NY Supreme Court records, repeat copies removed (statewide and the five city counties, 2016-2026) | Ch1 n734; Ch4 n653; Ch6 n734, n739, n9181, n9183, n9185, n9198, n9206; App C n653, n655, n657 | `02-court-record/trial-filings-unicourt/dedup-2026-12-19/` (METHOD.md, labor-law-filings-deduplicated.csv, counts.py, overlap.py) |
| All tort records, 2016-2023; e-filing switchover dates | Ch6 n9182, n9183 | `02-court-record/trial-filings-unicourt/filings-by-year-region.csv` (all_tort_records column); `dedup-2026-12-19/METHOD.md` |
| Every version of § 240 since 1885; word search of today's text | Ch1 n448, n76; Ch2 n472; App A n448, n472; App B n238 | `03-legal-history/statute-versions/` |
| The 55 reform bills, 2009-10 to 2025-26; Assembly committee actions; sponsors' bill histories | Ch1 n486; Ch2 n486, n491; App A n486-n539 | `03-legal-history/legislature-bills/` (bills-merged.csv has 55 rows; bill-actions-nysenate-2026-11-25.csv) |
| Coded appellate decisions, 1985-2026 | Ch4 n578, n591, n597; App B n425; App C n578-n614 | `02-court-record/appellate-decision-list/` (every decision in the count), `02-court-record/appellate-and-trial-tables/`, `02-court-record/queries/`, `02-court-record/coded-appellate-corpus/`. Exhibit 4.4 adds up the periods in `ad-240-theory-by-period.csv` (rows "worker fall only" and "neither") and the comparative_fault column of the decision list. |
| § 240(1) in the courts, 1855-2026; how the law allocated fault, 1885-2010; Court of Appeals vote tally (our readings of Koenig, Van Gaasbeck, Vincent and Mullen cite the decisions themselves; see ../sources/) | Ch3 n159, n372; App B n106, n107, n122, n140, n159, n362-n372 | `03-legal-history/doctrine/`, `02-court-record/court-of-appeals-votes/` (coa-vote-lines.csv, fault-allocation-events.csv) |
| No decision holding the worker-fault bar unconstitutional; the 1969 memorandum; the separation-of-powers principle | Ch3 n92; App B n92, n123, n164, n212 | A search and a reading, described in the note itself; the decisions are listed in `../sources/` |
| Trial-court rulings: 63 read by hand; time to first § 240(1) ruling in 202 cases | App C n670, n692 | `02-court-record/appellate-and-trial-tables/trial-240-time-to-ruling.csv`, `02-court-record/trial-filings-unicourt/sj-*.csv`. Case-level checks are withheld because they identify judges. |
| WCB comp claims: falls and falling objects in city construction, lawyer share, other industries, by accident year | Ch6 n9184, n9185, n9199, n9200, n9202-n9204, n9208 | `01-government-data/wcb-nyc-falls-by-industry-2026-12-19/` (query wcbq.py, raw wcb_ind.json); `01-government-data/wcb-claims/`, `wcb-sensitivity/`, `wcb-claims-rows-and-rates/` |
| City construction claims naming NYSIF, 2019 and 2023 | Ch8 n797, n9245 | `01-government-data/wcb-claims/wcb-nyc-district-composition-2019-2023.csv` (queries in `wcb-nyc-composition-queries-2026-11-25.json`) |
| Uninsured Employers Fund construction claims by Board district | Ch5 n1099 | `01-government-data/economics-wcb-acs-qcew/wcb-uef-*.csv` |
| Multi-year averages of union membership | Ch5 n1132 | `01-government-data/economics-wcb-acs-qcew/union-construction-by-state.csv` |
| NYSIF surplus and premium, 2013-2025; 2025 surplus to premium; NAIC same-method swing | Ch8 n9002, n9254-n9256 | `01-government-data/nysif-surplus/ch7-surplus-series.csv` (each value with its source page) |
| Construction fatality rates, NY, NJ and the median state; falls' share of deaths | Ch9 n1262, n9272-n9274 | `01-government-data/safety-bls-cfoi-rockefeller/` |
| Median approved loss cost multiplier (1.316) | Ch5 n9123 | Computed from DFS's published list of approved multipliers (July 1, 2026); see the link in the note |
| Arithmetic shown in the note (Exhibit 5.1; Chubb against CPI-U; excess-line tax; Appendix C) | Ch5 n9005; Ch7 n9221, n9227; Ch8 n9266; App C n657 | The inputs and the arithmetic are in the note |
| Premium-fraud cases, 2018-2025; court records and DA and federal releases | Ch5 n9129; Ch6 n9215 | Each case and release is listed with its source in Appendix E and `../sources/` |
| The Aon and Chubb figures can't be checked; our check of the listed reports | Ch7 n944, n948, n1036 | The reports are listed with the note in `../sources/` |
