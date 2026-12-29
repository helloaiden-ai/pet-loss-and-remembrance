# Saying goodbye to a pet

**An original survey of 242 pet owners about grief, farewell rituals and memorial services.**

I designed this questionnaire while exploring a pet funeral and memorial service. I wanted to know what people might want help with immediately after a loss, and which decisions they would prefer to make later. The distinction matters when a service can offer both a goodbye ceremony and a lasting reminder.

**[Open the interactive report](https://helloaiden-ai.github.io/pet-loss-and-remembrance/)** · [Read the study](REPORT.md) · [Explore the notebook](analysis.ipynb) · [Inspect the data](data/README.md)

![Among 120 people with prior pet loss, 72 recalled at least two of sadness, emptiness and guilt.](docs/emotions.svg)

## What I would build first

**Let people arrange a farewell without signing up for reminders.** Among the 120 respondents who had lost a pet, 52 rated both a formal goodbye and limiting continued exposure to reminders highly. Another question found that 26 would consider both keeping something belonging to their pet and temporarily avoiding reminders.

| Evidence | Design decision to test |
|---|---|
| 227 of 242 rated proper care for their pet’s remains highly. Only 136 called a ceremony important. | Show practical arrangements and fees first. Make a ceremony optional. |
| 54 of 75 people who recalled overwhelming sadness wanted a keepsake. The other 21 did not give a definite yes. | Offer private storage with a clear way to decline, revisit or delete. |
| 188 of 242 would consider an ideal memorial, but only 97 chose “very likely.” | Test a specific sample and price before forecasting demand. |

These are design hypotheses. The survey measured recalled feelings and stated preferences. It did not measure recovery, purchases or market size.

## Commercial pilot

[Read the business recommendation and cost model](REPORT.md#5-business-recommendation). In 104 of 242 responses, a definite wish for a keepsake coincided with high ratings for resemblance and willingness to share photos or video. I would test one framed portrait through two existing farewell providers, with a separate purchase decision and no automatic reminders.

At a proposed CNY 1,280 price and CNY 800 variable cost, seven fulfilled orders cover a CNY 3,000 setup budget. These are pilot assumptions. [Try different prices and costs in the break-even calculator](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#calculator).

## How I checked the data

I compared a 111-column recoded file with the original 75-column Chinese export. All 242 records aligned on age and 15 ratings. The check clarified that a legacy code of `0` meant **prior loss**, recovered 120 multi-select emotion responses and restored 50 answers in the CNY 5,000–10,000 band.

I used Python and pandas to check follow-up questions, split multi-select answers, and build aggregate tables. The analysis reports denominators, percentage-point differences and 95% intervals. It also checks how the results change under stricter rating thresholds and after excluding inconsistent responses.

## Explore or reproduce

The [interactive report](https://helloaiden-ai.github.io/pet-loss-and-remembrance/) runs in a browser without installation. For offline use, download the repository and open [docs/index.html](docs/index.html). The [written study](REPORT.md) and [notebook](analysis.ipynb) render directly on GitHub.

Python 3.10 or later is sufficient to rebuild the report, SVG figures and result tables from public counts. No external packages or network access are required for these steps.

```bash
python -m analysis.build
python -m unittest discover -s tests -v
```

| File | Purpose |
|---|---|
| [analysis/aggregate.py](analysis/aggregate.py) | Private export checks, field selection and aggregation |
| [analysis/metrics.py](analysis/metrics.py) | Denominator checks, Wilson intervals and Newcombe differences |
| [analysis/build.py](analysis/build.py) | Rebuilds the interactive report, charts and result tables |
| [data/counts.json](data/counts.json) | Published counts for all reported comparisons |
| [data/estimates.csv](data/estimates.csv) · [data/differences.csv](data/differences.csv) | Machine-readable proportions and comparisons |
| [data/quality.csv](data/quality.csv) | Coverage for the 34 fields used in analysis and validation |

**Privacy.** The original survey includes optional contact information and personal accounts. This repository shares aggregate counts only. See the [data guide](data/README.md) for definitions, limitations and the optional private workflow.
