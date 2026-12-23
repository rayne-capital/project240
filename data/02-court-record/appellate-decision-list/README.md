# The 3,674 appellate decisions behind our shares

**appellate-decisions.csv** lists every Appellate Division decision in the count, one row each: the case, the citation, the department, the year, how the outcome was coded, and a link.

- **outcome_code**: L = liability decided for the worker against at least one defendant; D = claim dismissed; F = left for trial; U = could not be classified and left out of every share.
- Totals: 1,505 L, 1,030 D, 863 F, 276 U. Of the 3,398 classified: 44.3%, 30.3%, 25.4%. To check them: `python3 ../scripts/totals_from_list.py`.
- **How it was coded**: by fixed text rules (`../queries/q00_coded.sql`) applied to a machine-written summary of each decision, not by reading each opinion. A hand check agreed on 53 of 55. Some decisions will be coded wrong. If you find one, tell us.
- **Year**: 199 rows have no year in our records and are left out of the tables by year and period. The citation usually shows it.
- The yes/no columns show whether the summary mentions a ladder, a scaffold, a falling object, sole proximate cause, a recalcitrant worker, or comparative fault.
- The summaries themselves are not published here. No trial judge is named.

**repeats-removed.csv** lists the 95 entries we took out so that each decision counts once.

- 66 Fourth Department decisions had been entered by docket number and again by citation. 11 had been entered twice under one citation. 16 were earlier versions that the court later replaced; only the final version counts. 2 were one ruling recorded twice.
- In 14 of the 95, the two entries had been coded differently. We read those opinions and set the outcome by hand. They are marked "reading the opinion" in the list.
- Before the repeats came out, the set was 3,769 decisions and the shares were 44.1%, 30.3% and 25.6%.
