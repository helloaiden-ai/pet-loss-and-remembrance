# Give pet owners time to decide

**[Try the interactive product case](https://helloaiden-ai.github.io/pet-loss-and-remembrance/)** · [Two-page product decision memo](https://helloaiden-ai.github.io/pet-loss-and-remembrance/brief.pdf) · [Business analysis](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html) · [Full study](REPORT.md)

**A family may want a keepsake and still need a break from reminders.** I would test a simple way to finish care today and come back to the decision later. The owner takes a discreet card with a link. The provider sends no follow-up message.

## What led me to this recommendation

I designed a Chinese-language survey and analyzed 242 responses while exploring a pet funeral service. Of 132 people who wanted a keepsake, **45 also said they might temporarily avoid reminders**. That raised a product question. Can owners leave without committing to a purchase or a call and still find the option later?

The survey shows that these preferences overlap. It leaves open whether providers already meet this need. I developed a [clickable prototype](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#prototype) and a [validation plan](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#plan) to check that before funding a full service.

## What I would test

| Product decision | How I would make it |
|---|---|
| Is there a problem to solve? | Review two providers’ processes and interview owners about decisions they postponed. Stop if returning privately already works. |
| Does the card help? | Compare later quote requests per 100 visits against a plain sheet carrying the same link. Keep the sheet alone if results are inconclusive. |
| Is the product viable? | Test a single framed portrait. At eight completed sales, a 10% partner fee would turn a modeled CNY 840 surplus into a CNY 184 loss. Negotiate terms before taking orders. |

The prototype is a simulation. All prices, costs and commercial thresholds are assumptions. No sales or business impact are claimed.

[Check the survey comparisons](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html#timing) · [Explore grief responses](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html#feelings) · [Try the cost model](https://helloaiden-ai.github.io/pet-loss-and-remembrance/research.html#calculator)

<details>
<summary>Data quality, privacy and reproduction</summary>

I checked an earlier recode against the original export, recovered 120 answers about grief and restored 50 budget entries. The report uses only aggregate counts. The original responses, personal stories and contact details stay private.

[Data guide](data/README.md) · [Analysis notebook](analysis.ipynb) · [Counts](data/counts.json) · [Estimates](data/estimates.csv) · [Group comparisons](data/differences.csv)

Open [the product case](docs/index.html) or the [BA report](docs/research.html) locally, or rebuild both pages, figures and tables with Python 3.10 or later. These steps require no external packages.

```bash
python -m analysis.build
python -m unittest discover -s tests -v
```

The [product memo](docs/brief.pdf) is a separate print export of [the editable brief](templates/brief.html). Use A4, background graphics and no browser headers or footers.

</details>
