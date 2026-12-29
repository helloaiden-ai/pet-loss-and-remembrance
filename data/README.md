# Data guide

[Study](../REPORT.md) · [Project overview](../README.md)

## Sources and privacy

The original Chinese questionnaire export has 242 rows and 75 columns. A separate hand-cleaned version contains the same number of rows and 111 derived fields. The original export supplies all counts. A cross-check against the earlier file is optional.

The [private aggregation script](../analysis/aggregate.py) reads a fixed list of 36 fields, validates their positions and checks their wording. It excludes respondent IDs, names, city, contact information and free-text supplements. The public data contains no individual records. Source-language strings in the parser match original question and option text. Reports, field identifiers and result tables use English.

The analysis checks duplicate response patterns across 35 selected fields after leaving out submission time. No exact duplicates were found. This cannot verify that each response came from a different person. The survey was fielded from January 17 to 21, 2026. Recruitment details are unavailable.

## Decisions made during the audit

| Check | Finding | Resolution |
|---|---|---|
| Alignment | Age and 15 rating columns agreed in row order across both files, including blanks. | Read original answers directly. Avoid joins on demographic characteristics. |
| Prior loss | The previous code `0` corresponds to yes for 120 people, while `1` corresponds to no for 122. | Use the direct answer in column 22. |
| Recalled feelings | The five earlier indicators held only zeros or blanks. The original question has 120 nonblank responses. | Split the original answers on full-width semicolons and count each option once per respondent. |
| Payment | All 50 responses in the CNY 5,000–10,000 band were missing in the earlier price field. | Restore the observed categories. Keep 25 branch blanks separate. |
| Multiple selections | Some previously coded sets represented at most one selection. The original payment question permits five. | Use set membership and a denominator of people, never the number of ticks. |
| Inconsistent history | 40 respondents without reported loss also selected prior funeral spending or months of distress. | Keep direct responses and publish a sensitivity check. |
| Option limits | 8 answers exceeded two selections in column 48, 1 in column 53 and 2 in column 63. Four answers in column 61 combined “none” with another choice. | Keep the original counts and compare key results after excluding over-limit or contradictory responses to the relevant item. |

Column numbers are one-based positions in the original export, not question numbers. [quality.csv](quality.csv) lists every field read by the analysis. It records nonblank and blank cells before transformation.

## Reading the public tables

- [counts.json](counts.json) contains aggregate inputs. The public build reconstructs full-sample counts by adding the two disjoint experience groups. Median age is calculated separately for the full sample.
- [estimates.csv](estimates.csv) reports group, measure, selection rule, numerator `k`, denominator `n`, proportion and Wilson 95% limits as fractions.
- [differences.csv](differences.csv) reports the two numerator/denominator pairs, difference A minus B and Newcombe 95% limits as fractions. Multiply by 100 for percentage points.

For `outcome_by_feeling`, A selected the feeling and B did not. For `avoid_ge4_by_formal_ge4`, A rated the formal goodbye at least 4 and B rated it below 4. For `intent_ge4_by_empty_ge5`, A rated anticipated emptiness 5, B rated it below 5, and the outcome is consideration in either of the two highest categories. For `experienced_minus_other`, A has prior loss and B has no reported prior loss.

## Count layout

| JSON key | Interpretation |
|---|---|
| `experienced`, `other` | Direct yes and no to previous pet loss. Each has the same layout. |
| `ratings` | Two counts per item, in order of rating 4–5 and rating 5. The consideration question uses ordered response categories from very unlikely (1) through very likely (5). |
| `joint.4`, `joint.5` | Both high, farewell only high, limiting reminders only high, neither high. The key sets the minimum rating. |
| `actions`, `keep_avoid` | Possible future choices. The pair table uses both, keep only, avoid only, neither. |
| `empty_intent` | Rows for anticipated emptiness 1–3, 4 and 5. Each row gives group size, consideration in the top two categories and consideration in the top category. |
| `memorial` | Yes, undecided, no, and want no further involvement. |
| `ceremony`, `branch`, `help` | Important, depends and unnecessary. The first two groups answered the helpfulness rating. |
| `feelings.selected`, `pairs` | Marginal and pair counts among 120 with prior loss. A pair includes people who also chose other feelings. |
| `feelings.core_count` | Counts selecting zero, one, two or three of sadness, prolonged emptiness and guilt. Calm acceptance and other are outside this subset. |
| `feelings.outcomes` | For each feeling and preference, the four cells are both, feeling only, preference only and neither. Preferences are a definite wish for a keepsake, possible support seeking, possible temporary avoidance and a ceremony judged important. |
| `time_to_decide` | Counts selecting possible temporary avoidance of reminders among respondents who want a keepsake and those undecided, respectively. Divide by the first two keepsake column totals. This cross-tab measures stated preferences. Timing, unmet need and actual take-up remain unobserved. |
| `ceremony_keepsake` | Each experience group and the sensitivity sample have a three-by-three table. Rows describe ceremony importance (important, depends, unnecessary). Columns describe keepsake interest (yes, undecided, no or prefer to end contact). Both questions apply to everyone. |
| `service.types` | Rows for important and depends. Columns are formal, private, customized and professionally arranged. |
| `service.custom` | High ratings in the resemblance follow-up, n = 163. |
| `service.requirements` | Ten substantive conditions among 217 respondents. “Other” and a non-commitment option are omitted from this display. |
| `service.intent`, `service.price` | Consideration categories from lowest to highest. Price counts follow the five observed CNY bands in the report, ascending. |
| `service.price_missing_by_score` | Rows for consideration scores 1–2, 3 and 4–5. Each contains the group size and number of blank budgets. |
| `venture.cremation`, `venture.undecided` | Counts choosing each route and those who would keep ashes if cremated. The conditional question has 82 answers. |
| `venture.storage`, `venture.ash_overlap` | Retain ashes, home storage, make a keepsake and both options. Overlap gives ash retention and any answer to the conditional question within the likeness group. |
| `venture.production`, `venture.prior_custom` | Within the 104, cumulatively add high ratings for repeated communication, a two-to-eight-week wait and higher cost. Past custom pet spending is a separate binary item. |
| `venture.use`, `venture.impressions` | Each has two rows, full and item-specific restricted. Use counts give group size, fixed display, private keeping and both. Impressions give size, acceptance of a paw or nose print and co-selection of temporary avoidance. |
| `likeness` | Counts meeting nested criteria for a proposed photo-based product. Start with definite keepsake interest, add resemblance rated 4–5, then willingness to share photos or videos rated 4–5. The field `ceremony_important` counts those who also called a ceremony important. Other subcounts cover prior loss, the sensitivity sample, willingness to wait, very likely interest in a fitting memorial, and recorded budgets. |
| `audit.flagged` | Among those reporting no prior loss, counts for both history flags, payment only, prolonged difficulty only and neither. |
| `audit.sensitivity` | Full sample after removing the union of the two flagged groups. |

For `ceremony_keepsake`, the overlap is the top left cell. The share without a definite yes to a keepsake uses the first row as the denominator. The share answering “depends” or “unnecessary” about a ceremony uses the first column. Both shares include people expressing uncertainty. Neither measures refusal of a priced offer.

The `likeness_preferences` rows in [estimates.csv](estimates.csv) use the sample named in the group column. When `likeness_preferences` itself is the group, the denominator is the 104 respondents who meet all three criteria, or the 101 with a budget for the price comparison. The proposed price and cost assumptions are separate from the observed counts.

The earlier questionnaire report supplies the factor and cluster summaries. Those are reported historical results, separate from the public count pipeline. No cluster labels are imputed to individuals. The service plan also draws on the original two-page flowchart. Both original PDFs remain private.

## Translation and measurement

“Limit reminders” abbreviates a preference to avoid continued contact with things associated with the pet. “Temporarily avoid reminders” is a separate choice in a multi-select coping question. Neither asks directly about messages. The suggested notification controls are a product hypothesis.

A “keepsake” covers anything the respondent wants to retain as a reminder, symbol or source of comfort. “Consideration” refers to a memorial method that closely matches emotional needs. The question did not name a specific custom item. “Prolonged emptiness” is a recalled feeling. “Anticipated emptiness” is a separate five-point item answered by all respondents.

## Rebuilding from a private export

This optional step requires the original file and pandas. The public analysis runs without either. Keep source files outside the repository. Run from the project root using Python 3.10 or later.

```bash
python -m pip install -r requirements.txt
python -m analysis.aggregate /path/to/original.csv --out work/review
```

To audit both versions, add `--legacy /path/to/previous.csv`. The command checks alignment before reporting discrepancies. Only the original questionnaire version is supported. Review changed response categories and routing before replacing any counts.

The public build uses the reviewed `data/counts.json`. To regenerate the shipped snapshot from the same private export, omit `--out`, then run `python -m analysis.build`. The written conclusions, notebook and report narrative are specific to this survey and require review for any new dataset.
