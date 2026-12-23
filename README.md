# Project 240: the open record on New York's Scaffold Law

Read the report: https://project240.org

This is the research behind *Project 240*, the rayne research report on New York Labor Law § 240(1). It lists every source the report cites, and holds the government data, the court record, the history of the statute, and the small programs that rebuild our numbers.

None of it is proprietary. It was made to be used by defense counsel, plaintiffs' counsel, judges, legislators, insurers, scholars, reporters, and anyone who wants to test what we found or go further. Take it, check it, build on it. If you find an error, tell us.

## Where to start

| If you want to... | Look here |
|---|---|
| Check the source behind a sentence in the report | **sources/SOURCES.md** lists every source note, chapter by chapter, with the citation, the page, a link where there is one, and the quoted passage for most court decisions and statutes. The same list as a spreadsheet: **sources/sources.csv**. One line per document: **sources/documents.csv**. |
| Find the data behind a figure marked "Our own research" | **data/OUR-RESEARCH-MAP.md** |
| Re-run the government figures yourself | The program in **data/06-replication/replicate/** pulls the public workers' comp, Census and Labor Department data again and compares it to the numbers we published. |
| Study the case law | **data/02-court-record/** (appellate decisions, Court of Appeals votes) and **data/03-legal-history/** (every version of the statute since 1885, the leading cases, the Legislature's bills) |
| See how we counted the lawsuits | **data/02-court-record/trial-filings-unicourt/dedup-2026-12-19/** (the method, the yearly counts and the programs) |

## What's in the data folder

| Folder | What it holds |
|---|---|
| 01-government-data | Workers' Compensation Board claims, Census and Labor Department workforce counts, union data, comp insurance rates, fatality rates, the State Insurance Fund's surplus |
| 02-court-record | Appellate decisions on § 240(1), Court of Appeals votes, trial-court totals, and the programs that made the tables |
| 03-legal-history | Every version of the statute since 1885, the leading cases, the Legislature's bills |
| 06-replication | The programs that re-run our figures |

## What is not here

- Paid treatises, paid databases, and papers we bought or that sit behind a paywall. We cite them and link to them (data/REFERENCE-LINKS.md) but can't share copies.
- Anything that identifies an individual trial judge. Trial judges appear only as Judge 1, Judge 2, and so on.
- Our internal working notes and drafts.
- The individual court records behind the lawsuit counts, which come from a paid service. The yearly totals and the method are here.

## Using this material

You may use, copy and build on the data and the written material for any purpose, including commercial use, as long as you credit **Project 240, rayne research (2026)**. That is the Creative Commons Attribution license (CC BY 4.0, see LICENSE-DATA). The programs are under the MIT license (LICENSE-CODE), which also allows any use.

## Corrections and new sources

If you find an error, or know a source we missed, tell us: open an "issue" on this page (GitHub's comment box for a repository) or propose the change directly. You can also write to admin@raynecapital.co. We review every suggestion. Corrections and new sources that hold up are added to the record; nothing changes here without our review.

You can also take a full copy of everything (on GitHub this is called a "fork") and build your own work on it, as long as you credit Project 240.

## Keeping the source list current

The program **tools/build_sources.py** rebuilds the sources folder from the report's website, so the list always matches the published text.
