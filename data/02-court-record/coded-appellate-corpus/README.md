# Coded appellate decisions

- **coded-opinions.csv**: one row per decision, with the terms each opinion uses ("absolute liability", "strict liability", "non-delegable", "without regard to fault", comparative negligence) and how it uses them (quoted, quoted with a citation, or in the court's own words). Column definitions are at the top of code_terms.py.
- **tables.json**: the same counts by decade and court level.
- **code_terms.py**: the coding script. It needs the opinion texts, which are not published here because some are licensed; set P240_FROZEN, P240_SET_B and P240_TEXTS to point at your own copies.

Rows with text_kind "passages" were searched in excerpted holding passages only, so a term missing there may still appear elsewhere in the opinion.
