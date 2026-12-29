# 3D-printed pet memorials

**[Explore the founder case study](https://helloaiden-ai.github.io/pet-loss-and-remembrance/)** · [Four-page report (PDF)](https://helloaiden-ai.github.io/pet-loss-and-remembrance/brief.pdf) · [Interactive BA report](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html) · [Written research](REPORT.md)

I explored starting a pet funeral service that could help families say goodbye and keep a recognizable miniature of their pet. I designed the questionnaire, analyzed 242 responses and mapped the service from first contact to delivery.

![Three illustrative concepts for the same corgi, including a stylized figure, a realistic miniature and a personalized urn](docs/memorial-concepts.jpg)

*AI-generated concept art for the portfolio. Respondents never saw these designs.*

## What I would build first

**I would test a custom figurine with an existing aftercare provider.** My first design question is how much detail it takes for an owner to recognize their pet. My first business question is whether the price can cover the work.

| Finding | Decision to test |
|---|---|
| 104 of 242 wanted a keepsake, valued resemblance and were open to sharing images. | Compare a stylized figure and a realistic miniature of the same pet. Require the owner’s approval before printing. |
| Among those 104, 76 accepted a paw or nose print. Of those 76, 30 also said they might temporarily avoid reminders. | Offer an optional imprint separately. Let the owner decide about a model later. |
| Of 66 respondents who would keep ashes, 31 selected home storage and 19 selected making a keepsake. Eight chose both. | Investigate a personalized urn separately. Start with an empty outer box that fits the provider’s sealed container. |

[Compare the concepts](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#prototype) · [Walk through the service](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#journey) · [Test the cost of artist time](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#calculator)

The original research is complete. The service walkthrough is a simulation. Prices, production costs, thresholds and commercial outcomes are proposed scenarios. The survey measured no orders, style preferences or treatment effects.

<details>
<summary>Data quality, privacy and reproduction</summary>

I checked an earlier recode against the original export, recovered 120 answers about grief and restored 50 budget entries. The report uses only aggregate counts. The original responses, personal stories, contact details and source PDFs stay private. The original segmentation summary is attributed separately in the [research notes](REPORT.md).

[Data guide](data/README.md) · [Analysis notebook](analysis.ipynb) · [Counts](data/counts.json) · [Estimates](data/estimates.csv) · [Group comparisons](data/differences.csv)

Open [the product case](docs/index.html) or the [BA report](docs/research.html) locally, or rebuild both pages, figures and tables with Python 3.10 or later. These steps require no external packages.

```bash
python -m analysis.build
python -m unittest discover -s tests -v
```

The [founder report](docs/brief.pdf) is a separate print export of [the editable brief](templates/brief.html). Use A4, background graphics and no browser headers or footers.

</details>
