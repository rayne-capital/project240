# Construction union membership and coverage by state (CPS, unionstats.com)

Compiled 2026-11-25. Every number below was read from the page at the URL given in its row. Nothing was estimated or interpolated.

## Construction union membership and coverage, 2009-2024

**Source.** Barry T. Hirsch, David A. Macpherson and William E. Even, *Union Membership and Coverage Database from the CPS*, unionstats.com. The site asks users to cite it; the 2023 sheet carries the notice "Copyright 2026 by Barry T. Hirsch, David A. Macpherson, and William E. Even. The use of this data requires citation."
- **State rows.** These come from the table "Union Membership, Coverage, Density and Employment by State: YYYY", sector **"Priv. Construction"** (private-sector wage and salary workers in construction), at `https://unionstats.com/state/htm/state_YYYY_files/sheet001.htm`. Each `state_YYYY.htm` page is an Excel frameset, so the data sits in the `_files/sheet001.htm` frame.
- **U.S. row.** The state table has **no U.S. total row**. For the U.S. we used the table "Union Membership, Coverage, Density and Employment by Industry: YYYY", row "770 CONSTRUCTION", at `https://unionstats.com/ind/htm/ind_YYYY_files/sheet001.htm`. That row covers **all wage and salary workers in the construction industry, including the small number in the public sector**. It is therefore close to, but not strictly the same as, the state "Priv. Construction" sector. (For comparison, BLS Table 3 reports private-industry construction separately.)
- **Columns.** sample_n is the number of CPS observations ("Obs"). employment_k, members_k and covered_k are in thousands.

The full table, including employment, members and covered, is in `union-construction-by-state.csv` in this folder. The core columns are:

```
year,state,membership_pct,coverage_pct,sample_n,source_url
2009,NY,26.4,27.5,360,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,NJ,25.9,25.9,158,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,CT,17.0,17.6,185,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,PA,20.3,20.3,264,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,IL,37.8,37.8,249,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,TX,3.8,4.4,607,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,CA,17.6,18.0,666,https://unionstats.com/state/htm/state_2009_files/sheet001.htm
2009,US,16.0,16.7,9331,https://unionstats.com/ind/htm/ind_2009_files/sheet001.htm
2010,NY,27.5,28.6,300,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,NJ,20.1,21.3,167,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,CT,17.3,17.3,151,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,PA,26.5,27.8,218,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,IL,34.5,34.9,186,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,TX,2.0,2.7,580,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,CA,15.7,16.5,643,https://unionstats.com/state/htm/state_2010_files/sheet001.htm
2010,US,14.6,15.3,8551,https://unionstats.com/ind/htm/ind_2010_files/sheet001.htm
2011,NY,23.7,25.9,299,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,NJ,23.1,23.8,165,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,CT,20.3,20.3,164,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,PA,25.4,26.3,240,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,IL,33.7,33.7,196,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,TX,2.5,3.1,596,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,CA,16.9,18.2,623,https://unionstats.com/state/htm/state_2011_files/sheet001.htm
2011,US,15.2,16.1,8591,https://unionstats.com/ind/htm/ind_2011_files/sheet001.htm
2012,NY,21.1,21.9,307,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,NJ,24.5,24.5,165,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,CT,11.4,12.1,148,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,PA,20.4,20.8,235,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,IL,38.2,39.9,207,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,TX,3.8,4.3,547,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,CA,15.9,16.4,677,https://unionstats.com/state/htm/state_2012_files/sheet001.htm
2012,US,14.4,15.1,8449,https://unionstats.com/ind/htm/ind_2012_files/sheet001.htm
2013,NY,25.2,25.9,301,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,NJ,24.3,25.1,162,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,CT,15.6,16.4,165,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,PA,23.9,24.3,239,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,IL,36.5,36.9,217,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,TX,2.8,3.1,607,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,CA,16.5,17.5,691,https://unionstats.com/state/htm/state_2013_files/sheet001.htm
2013,US,15.3,16.2,8710,https://unionstats.com/ind/htm/ind_2013_files/sheet001.htm
2014,NY,31.3,32.2,336,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,NJ,22.4,22.4,184,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,CT,15.2,16.9,139,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,PA,19.2,20.6,228,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,IL,36.9,37.3,217,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,TX,2.8,2.9,649,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,CA,16.3,17.1,710,https://unionstats.com/state/htm/state_2014_files/sheet001.htm
2014,US,15.1,16.0,9193,https://unionstats.com/ind/htm/ind_2014_files/sheet001.htm
2015,NY,29.6,31.0,310,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,NJ,18.2,18.2,170,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,CT,10.6,11.3,83,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,PA,20.7,21.1,210,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,IL,36.0,36.5,212,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,TX,2.7,2.8,649,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,CA,18.1,19.0,705,https://unionstats.com/state/htm/state_2015_files/sheet001.htm
2015,US,14.0,14.8,9094,https://unionstats.com/ind/htm/ind_2015_files/sheet001.htm
2016,NY,30.7,31.6,312,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,NJ,22.4,22.4,163,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,CT,15.9,16.9,77,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,PA,17.1,17.5,242,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,IL,36.7,37.2,231,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,TX,2.1,2.5,722,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,CA,18.4,19.6,720,https://unionstats.com/state/htm/state_2016_files/sheet001.htm
2016,US,14.7,15.5,9402,https://unionstats.com/ind/htm/ind_2016_files/sheet001.htm
2017,NY,24.4,26.3,346,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,NJ,29.8,29.8,156,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,CT,14.4,14.4,88,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,PA,21.7,22.4,255,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,IL,41.0,41.4,185,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,TX,3.2,3.6,691,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,CA,17.9,18.9,732,https://unionstats.com/state/htm/state_2017_files/sheet001.htm
2017,US,14.9,15.7,9522,https://unionstats.com/ind/htm/ind_2017_files/sheet001.htm
2018,NY,20.5,21.0,328,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,NJ,22.1,23.1,163,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,CT,20.1,21.2,89,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,PA,26.3,27.6,210,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,IL,35.6,36.9,199,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,TX,4.0,5.1,740,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,CA,15.9,17.0,730,https://unionstats.com/state/htm/state_2018_files/sheet001.htm
2018,US,13.6,14.6,9547,https://unionstats.com/ind/htm/ind_2018_files/sheet001.htm
2019,NY,23.7,26.7,356,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,NJ,17.8,18.2,168,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,CT,12.8,12.8,82,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,PA,21.9,21.9,228,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,IL,32.5,34.1,184,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,TX,3.0,3.6,655,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,CA,18.5,19.2,769,https://unionstats.com/state/htm/state_2019_files/sheet001.htm
2019,US,13.5,14.5,9406,https://unionstats.com/ind/htm/ind_2019_files/sheet001.htm
2020,NY,24.4,26.1,263,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,NJ,21.5,21.5,148,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,CT,22.4,22.4,68,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,PA,21.7,22.9,176,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,IL,30.7,31.5,156,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,TX,3.4,3.7,546,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,CA,18.3,19.9,693,https://unionstats.com/state/htm/state_2020_files/sheet001.htm
2020,US,13.4,14.2,8054,https://unionstats.com/ind/htm/ind_2020_files/sheet001.htm
2021,NY,29.5,31.7,228,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,NJ,26.9,28.1,141,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,CT,15.4,15.4,64,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,PA,27.2,27.9,200,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,IL,34.5,35.9,163,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,TX,1.8,2.4,590,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,CA,14.8,16.3,701,https://unionstats.com/state/htm/state_2021_files/sheet001.htm
2021,US,13.4,14.5,8232,https://unionstats.com/ind/htm/ind_2021_files/sheet001.htm
2022,NY,18.5,18.5,227,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,NJ,20.7,23.0,129,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,CT,14.0,14.0,71,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,PA,25.8,25.8,198,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,IL,33.0,33.9,185,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,TX,3.8,4.1,603,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,CA,15.2,16.3,690,https://unionstats.com/state/htm/state_2022_files/sheet001.htm
2022,US,12.6,13.4,8092,https://unionstats.com/ind/htm/ind_2022_files/sheet001.htm
2023,NY,18.8,18.8,257,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,NJ,12.2,13.0,125,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,CT,13.8,16.5,62,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,PA,20.7,21.7,164,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,IL,27.6,28.2,173,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,TX,1.8,2.2,555,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,CA,16.8,17.9,632,https://unionstats.com/state/htm/state_2023_files/sheet001.htm
2023,US,11.5,12.3,7927,https://unionstats.com/ind/htm/ind_2023_files/sheet001.htm
2024,NY,20.7,21.4,269,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,NJ,15.6,15.6,133,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,CT,8.7,8.7,71,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,PA,16.6,16.6,172,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,IL,26.1,26.8,145,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,TX,2.1,2.3,602,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,CA,12.5,14.8,675,https://unionstats.com/state/htm/state_2024_files/sheet001.htm
2024,US,11.0,11.9,7950,https://unionstats.com/ind/htm/ind_2024_files/sheet001.htm
```

### Key comparison: membership % (coverage %)

| Year | NY | NJ | IL | US (ind. 770) |
|---|---|---|---|---|
| 2010 | 27.5 (28.6) | 20.1 (21.3) | 34.5 (34.9) | 14.6 (15.3) |
| 2015 | 29.6 (31.0) | 18.2 (18.2) | 36.0 (36.5) | 14.0 (14.8) |
| 2019 | 23.7 (26.7) | 17.8 (18.2) | 32.5 (34.1) | 13.5 (14.5) |
| 2023 | 18.8 (18.8) | 12.2 (13.0) | 27.6 (28.2) | 11.5 (12.3) |
| 2024 | 20.7 (21.4) | 15.6 (15.6) | 26.1 (26.8) | 11.0 (11.9) |

### Method notes and caveats
- **Data source.** The figures are tabulations of the CPS monthly outgoing-rotation-group earnings files (wage and salary workers aged 16 and over). "Members" are union members. "Covered" means members plus non-members covered by a collective bargaining agreement. Self-employed workers are excluded, and that matters in construction.
- **Small samples.** Annual state construction cells contain only about 60-360 observations for NY, NJ, CT, PA and IL (CT is about 62-185). As a rough guide, a share near 20% from n of about 250 has a binomial standard error of about 2.5 points before design effects, so about ±5 points at 95%. For CT, at n of about 70, it is about ±9-10 points. Year-to-year swings of 5-10 points (for example NY 29.5% in 2021 versus 18.5% in 2022, NJ 29.8% in 2017 versus 22.1% in 2018, CT 22.4% in 2020 versus 8.7% in 2024) are largely sampling noise. **Compare multi-year averages, not single years.** Hirsch and Macpherson publish no standard errors. The figures above are rough calculations from the published n, not published margins.
- **Where workers are counted.** The CPS records state of **residence**, not worksite. NY construction rates include NJ and CT residents only if they live in NY, and the reverse also holds. This matters for the NYC metro area.
- **Breaks in series.** The 2020-2021 figures are affected by COVID-era CPS response problems. Industry coding changed with Census 2012 and 2017 industry codes. The CIC code 770 label is the same across years.
- **Industry versus occupation.** These are **industry** figures. They include office and managerial staff of construction firms and exclude construction-trade workers employed in other industries.
- **Agreement with BLS.** The U.S. 2024 construction membership rate here (11.0%, all construction wage and salary) is consistent in magnitude with ABC's reading of BLS data (89.3% non-union in 2023, which implies about 10.7%). The BLS release counts private construction only, so small differences are expected.
- **Not covered.** Rates broken out by NY region (NYC versus upstate) are not on unionstats. Getting them would require CPS microdata (IPUMS CPS or the BLS OGR files) with the metro-area codes.

### Related secondary sources seen (not used for numbers)
- ABC Newsline, "State-by-State Construction Union and Nonunion Data Now Available" (2020 data). It reports the U.S. construction rate as 12.7% and points to unionstats Table II. The ABC page is no longer online; the data it points to is at https://www.unionstats.com/
- ABC Empire State Chapter, "80% of New York Construction Workers Do Not Belong to a Union" (2024-01-29). It uses unionstats 2023 data. https://www.abcnys.org/ny-construction-workforce/

Counts of H-2B construction positions by state are in `h2b-construction-by-state.md`.
