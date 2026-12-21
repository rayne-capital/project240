# Same city, other industries: falls and falling-object comp claims (live query, 19 Dec 2026, 18:05 UTC)
Source: NY WCB "Assembled Workers' Compensation Claims: Beginning 2000", data.ny.gov jshw-gkgu (government). Query in wcbq.py; raw output wcb_ind.json.
Filter: injured_in_county_name in the five NYC counties; WCIO cause 25 (fall from different level), 26 (fall from ladder or scaffolding), 28 (fall into openings), 75 (struck by falling or flying object); accident year 2015-2024; grouped by 2-digit NAICS industry_code; lawyer = atty_rep_ind 'Y'.

| Year | Construction (23) claims / with lawyer | All other industries claims / with lawyer |
|---|---|---|
| 2015 | 1,117 / 705 | 5,571 / 1,731 |
| 2016 | 1,182 / 654 | 6,261 / 1,837 |
| 2017 | 1,112 / 650 | 6,650 / 1,922 |
| 2018 | 1,176 / 722 | 6,707 / 1,764 |
| 2019 | 1,156 / 735 | 6,568 / 1,829 |
| 2020 | 826 / 564 | 4,328 / 1,514 |
| 2021 | 1,021 / 711 | 4,942 / 1,733 |
| 2022 | 1,312 / 1,020 | 5,879 / 1,802 |
| 2023 | 1,594 / 1,284 | 5,936 / 1,921 |
| 2024 | 1,061 / 791 | 5,435 / 1,632 |
2019->2023: construction claims +38%, with lawyer +75%; all other industries claims -10%, with lawyer +5%. ("Other" excludes 3 to 33 rows with no industry code.)

Ladder-or-scaffold falls only (cause 26), same counties:
construction 2019 491 (343 lawyer) -> 2023 816 (710); other industries 730 (297) -> 795 (439). Construction +66%; others +9% (their lawyered ladder claims +48%; many non-construction repair, painting and cleaning jobs at height are also covered by § 240(1)).
