# Validation of the appellate coding (queries/q00_coded.sql)

Date: 2026-11-24. Coder: Project 240. Unit: one Appellate Division decision whose two machine-written description fields (`disposition`, `summary_synthesis`) mention § 240 and summary judgment.

## What was checked
For each sampled decision, the hand coder read the disposition and summary text and recorded the end state of the § 240(1) claim after the appeal (L = plaintiff holds summary judgment on § 240(1) liability against at least one defendant; D = the claim is dismissed or held inapplicable as to the moving defendant; F = neither side prevails as a matter of law; U/other = the text does not say, or the appeal did not reach § 240(1)). The hand code was then compared with the SQL code.

Samples are drawn deterministically: `order by md5(aid || '<seed>') limit n`, so anyone with database access can redraw the same rows.

## Results
| Round | Rules | Seed | n | Unclassified (U) | Classified | Agree | Agreement |
|---|---|---|---|---|---|---|---|
| Development 1 | v2 | val1 | 60 | 12 | 48 | 39 | 81% |
| Development 2 | v3 | val2 | 80 | 7 | 72 (1 ambiguous excluded) | 66 | 92% |
| Development 3 | v4/v5 | val3 | 60 | 10 | 49 (1 ambiguous excluded) | 45 | 92% |
| Development 4 | v5 | val4 | 80 | 7 | 72 (1 ambiguous excluded) | 67 | 93% |
| Development 5 | v6 | val5 | 50 | 3 | 46 (1 ambiguous excluded) | 39 | 85% |
| **Held-out (final)** | **v7** | **val6** | **60** | **5** | **55** | **53** | **96%** |

Rules were revised after each development round to fix the errors that round exposed; the final rules (v7) were then scored once on a fresh sample (val6) and not changed afterward. The held-out figure is the one to cite. The development rounds show the range a reader should expect: roughly 85% to 96% agreement on classified decisions, with 4% to 20% of decisions left unclassified.

## Direction of the errors
In the held-out round both errors were cases the rules coded D or L where the hand coder read a split result (summary judgment for the plaintiff against one defendant, dismissal or reinstatement as to another). Across the development rounds, errors ran in both directions (L coded as F or D and the reverse) in similar numbers, so the shares in the chapter are not pushed systematically toward either side. Unclassified decisions are excluded from every share; the chapter reports how many there are.

## Limits that travel with every number
1. The coded text is a machine summary of each opinion, not the opinion. A summary that misstates the holding will be coded as misstated.
2. One decision can resolve several motions against several defendants. The coding records one end state per decision, with L taking precedence when the plaintiff obtained § 240(1) summary judgment against anyone.
3. The corpus is the Appellate Division's published § 240(1)/§ 241(6) decisions that a CourtListener search returned (collection `ad-supply`) plus smaller targeted collections. Appeals are a selected subset of motions: parties appeal the rulings they think they can change, and settled cases never reach the Appellate Division.
4. The rules in `queries/` run on 3,769 entries. 95 of those were repeats and were removed afterward, so the published tables count 3,674 decisions. In 14 cases the two entries had been coded differently, and the outcome was set by reading the opinion. See `appellate-decision-list/`. The checks above were drawn before the repeats came out.
