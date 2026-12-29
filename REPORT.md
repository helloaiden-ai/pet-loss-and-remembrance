# Saying goodbye to a pet

*An exploratory study of grief, farewell rituals and memorial choices · January 17–21, 2026*

[Interactive report](https://helloaiden-ai.github.io/pet-loss-and-remembrance/) · [Project overview](README.md) · [Analysis notebook](analysis.ipynb) · [Methods and field guide](data/README.md)

## The decision

If a pet funeral service helps a family say goodbye, should it also encourage them to keep a reminder of their pet?

**Give people separate choices about the farewell, the keepsake and future contact.** In this survey, some respondents wanted a formal goodbye and also wanted distance from reminders. Even people who remembered overwhelming sadness differed in whether they wanted to keep something. A service can accommodate both preferences by making each step optional.

**Commercial recommendation.** [Test a framed portrait through two existing providers](#5-business-recommendation). At an illustrative CNY 1,280 price and CNY 800 variable cost, seven completed orders would cover a CNY 3,000 setup budget.

## Who answered

I designed a Chinese-language questionnaire and collected 242 responses. The median age was 30. There were 124 cat owners and 120 dog owners, including 32 who had both. The recruitment channel and sampling frame are unknown, so the percentages describe these respondents.

The analysis distinguishes three kinds of answers.

| Question | Who answered | What the response tells us |
|---|---:|---|
| What feelings stood out when your pet died? | 120 with prior loss | A retrospective account of a specific experience |
| If your pet died, what might you want or do? | All 242 | A possible future response, even among those with prior loss |
| What would you pay for a memorial that closely matched your emotional needs? | 217 with a recorded budget | A hypothetical amount for an unspecified offer |

The original export includes survey answers in Chinese. The labels here are English translations or summaries. The data support analysis of self-reported feelings and preferences. There is no need to infer emotions from text or assign a grief score to individuals.

## 1. What people remembered

![Recalled feelings among people who had lost a pet](docs/emotions.svg)

Among the 120 respondents who had lost a pet, 75 selected overwhelming sadness, 68 selected prolonged emptiness, 67 selected guilt, 16 selected calm acceptance and one selected another feeling. The other 122 respondents skipped this question. Counting their blanks as negative answers would halve the apparent prevalence of each feeling.

**72 of 120 selected at least two of sadness, emptiness and guilt** (60.0%, 95% Wilson interval 51.1–68.3%). Of those 72, 45 selected exactly two and 27 selected all three. Taking all five response options into account, 75 people selected multiple feelings.

| Pair selected together | People | Share of 120 |
|---|---:|---:|
| Sadness and prolonged emptiness | 49 | 40.8% |
| Sadness and guilt | 39 | 32.5% |
| Prolonged emptiness and guilt | 38 | 31.7% |

Each pair includes the 27 people who selected all three. Adding the three rows would count those people more than once. Selecting several feelings tells us about overlap, not their intensity or duration.

### What would these respondents choose?

I compared respondents who selected each feeling with those who left it unmarked. Both groups had lost a pet. Here are three contrasts that suggest different questions for a follow-up interview.

| Feeling and subsequent preference | Selected feeling | Left unmarked | Difference in percentage points (95% interval) |
|---|---:|---:|---:|
| Sadness → want to keep something | 54/75 (72.0%) | 12/45 (26.7%) | +45.3 (+27.2 to +59.3) |
| Emptiness → might temporarily avoid reminders | 44/68 (64.7%) | 20/52 (38.5%) | +26.2 (+8.2 to +42.0) |
| Guilt → might seek support from others | 32/67 (47.8%) | 10/53 (18.9%) | +28.9 (+11.9 to +43.3) |

These are three of [12 exploratory comparisons](data/differences.csv) across three feelings and four preferences. The arrow indicates which answers were compared. The survey cannot establish a causal sequence. People could select several feelings, so the contrasts overlap. Differences may also reflect the circumstances of the death, prior attachment or time since loss.

One practical detail matters for service design. Even among people who selected overwhelming sadness, **21 of 75 did not give a definite yes to keeping something**. A provider should ask each person what they want. These responses give no basis for targeting sales by emotional vulnerability.

## 2. A goodbye and some distance can coexist

![Overlapping preferences for a formal goodbye and limited reminders among 120 respondents](docs/overlap.svg)

Among the 120 with prior loss, 92 rated wanting a formal goodbye at 4 or 5, and 67 did the same for preferring to limit ongoing contact with reminders. The latter item referred broadly to things associated with the pet. It did not specifically ask about digital notifications.

| Formal goodbye | Limit ongoing reminders, 4–5 | Limit ongoing reminders, 1–3 | Total |
|---|---:|---:|---:|
| 4–5 | 52 | 40 | 92 |
| 1–3 | 15 | 13 | 28 |
| **Total** | **67** | **53** | **120** |

The overlap was 52/120 (43.3%, 95% interval 34.8–52.3%). It fell to 26/120 (21.7%) when both ratings had to be 5. The size of the group depends on where the cutoff is drawn.

A separate question is whether people wanting a formal goodbye are *more likely* to want fewer reminders. The corresponding rates were 52/92 (56.5%) and 15/28 (53.6%). The difference was just 3.0 percentage points, with an interval from −16.8 to +23.2. The two preferences clearly coexist, but this comparison leaves their association uncertain.

The multiple-choice coping question offers a useful cross-check. **26/120** selected both keeping fur or belongings and temporarily avoiding reminders. This is a separate measurement from the 26 who rated both statements 5. Equal counts do not imply the same people.

## 3. What a farewell service could offer

### Start with care and timing

Proper care for the pet’s remains received a high rating from 227/242 respondents (93.8%). When asked about a ceremony, 136 (56.2%) called it important, 78 (32.2%) said it depended on the situation and 28 (11.6%) felt no need for one.

Of the 28 who declined, 21 wanted to cope privately. Among the 214 who answered the ceremony follow-up, preferred formats varied.

| Preferred format | Ceremony important (n = 136) | Depends (n = 78) | Total (n = 214) |
|---|---:|---:|---:|
| Formal, with a set sequence | 58 | 18 | 76 |
| Simple and private | 37 | 36 | 73 |
| Fully customized | 32 | 17 | 49 |
| Arranged by a professional provider | 9 | 7 | 16 |

Respondents who were unsure about a ceremony most often chose a simple, private format (36/78). Among the 209 who answered the customization question, atmosphere (121) and setting (112) were common choices. A small private option deserves testing alongside a guided ceremony.

Of those who answered the ceremony follow-up, 173/214 rated its expected helpfulness at 4 or 5. The survey did not track emotional recovery.

### Make keepsakes optional

After arrangements were complete, 132/242 (54.5%) wanted to keep something, 71 were undecided, 27 wanted nothing and 12 wanted the process to end without further contact.

The **203** interested or undecided respondents rated how important a resemblance to their pet would be. **163** gave it a 4 or 5. Only these 163 answered questions about making a resembling memorial. Among them, 152 were receptive to providing photos or video, 142 to waiting two to eight weeks, 134 to repeated consultations and 126 to higher cost. Using these percentages for all pet owners would overstate what the survey shows.

### Treat stated budgets cautiously

When asked about a memorial that closely fit their emotional needs, 97/242 (40.1%) said they were very likely to consider it, and 91 said there was some chance. Together they account for 188/242 (77.7%). The wording invites respondents to imagine an ideal fit. It gives no product specifications or actual checkout decision.

| Recorded budget in CNY | People | Share of 217 |
|---|---:|---:|
| Below 500 | 43 | 19.8% |
| 2,000–5,000 | 109 | 50.2% |
| 5,000–10,000 | 50 | 23.0% |
| 10,000–30,000 | 13 | 6.0% |
| 30,000 or more | 2 | 0.9% |

The 217 include 29 unsure respondents. All 25 who chose one of the two unlikely answers have blank budgets. There is no observed 500–2,000 band, and the original list of offered choices is unavailable. The highest band is open-ended. I therefore did not infer an average spend, a selling price or a revenue forecast from these bands.

Among the same 217, the most commonly selected payment conditions were expressing their feelings (106), easing the sense of loss (100), satisfaction with the product (94) and durability or suitability for burial together (86). Respondents could select up to five. An expectation of relief is not evidence that a product can deliver it.

## 4. How stable are these results?

**Changing a threshold can reverse a comparison.** Among people with prior loss, interest in a fitting memorial was 15/23 for those who rated expected emptiness 1–3, 31/33 at 4, and 48/64 at 5. Splitting at 4 gave a difference of +16.2 percentage points (95% interval −2.0 to +37.6). Splitting at 5 gave −7.1 points (−21.3 to +7.8). There is no consistent upward pattern. This five-point question is separate from recalling prolonged emptiness after a past death.

**Some reported histories are ambiguous.** Of 122 respondents who said they had never lost a pet, 33 reported paying at least CNY 1,000 for a pet funeral or cremation and 15 reported struggling with a pet’s death for months. Eight selected both, leaving 40 unique cases. Some may have paid on behalf of someone else. I retained their direct answers and repeated key calculations without them.

| Measure | All 242 | Excluding 40 (n = 202) |
|---|---:|---:|
| Formal farewell and limited reminders both rated 4–5 | 109 (45.0%) | 83 (41.1%) |
| Ceremony important | 136 (56.2%) | 106 (52.5%) |
| Definite wish for a keepsake | 132 (54.5%) | 109 (54.0%) |
| Some chance or very likely to consider a fitting memorial | 188 (77.7%) | 151 (74.8%) |
| Very likely only | 97 (40.1%) | 72 (35.6%) |

The 120 respondents in the recalled-feeling analysis were unaffected. Comparisons with the no-prior-loss group deserve additional caution.

## 5. Business recommendation

**Pilot a framed pet portrait through two existing farewell providers in one city.** Keep the ceremony and the portrait separately priced. Let owners purchase the portrait later, even if they skipped the ceremony. Hold off on leasing a dedicated venue, buying equipment or building a subscription service until real orders cover delivery costs.

### Who to serve first

Start with owners who ask for a keepsake that looks like their pet and are comfortable supplying pictures. I checked the overlap in the original answers before proposing this product.

| Preferences in the same response | People | Share of all 242 |
|---|---:|---:|
| Definitely want to keep something | 132 | 54.5% |
| Also rate resemblance 4 or 5 | 111 | 45.9% |
| Also rate sharing photos or video 4 or 5 | 104 | 43.0% |

These are nested preferences. No one was shown a portrait or asked to order one. The final combination appears in 53/120 respondents with prior loss (44.2%) and 81/202 after the history exclusions (40.1%). The case for a small test survives both checks.

Among the 104, 94 were receptive to waiting two to eight weeks. Only 66 were very likely to consider an ideal memorial. Of 101 who recorded a budget, 65 chose CNY 2,000–5,000. That amount covers an unspecified ideal memorial and cannot establish a price for a portrait. **Use these results to select a prototype. Do not multiply 43.0% by a local pet population to forecast sales.**

### What the customer sees

| Customer request | Offer | Commercial decision |
|---|---|---|
| “I need to arrange care.” | A one-page checklist with timing, responsibilities and itemized partner fees. | Provide the guide free. The partner quotes and bills for care independently. |
| “I want to say goodbye.” | Offer a simple private farewell or a guided ceremony in the partner’s existing space. | Ask the provider for a separate, written quote. A memorial purchase is never required. |
| “I want something that looks like my pet.” | One A4 framed portrait from 3–5 photos, a private digital proof, one revision and delivery within four weeks. | Test one public price of **CNY 1,280** including standard delivery. Produce only after approval. |
| “I need time.” | A take-home card with a sample and a link that can be used later. | No automatic follow-up, anniversary messages or sales incentives tied to a recent loss. |

A photo-based product lets the team test resemblance, communication and delivery without taking custody of ashes or fur. Establish a deletion date for uploaded photos before accepting orders. Ask separately before using a finished piece in a portfolio. Never promise that a purchase will ease grief.

### Can a small pilot cover its costs?

The price, costs and targets below are **planning assumptions**. Validate them with supplier quotes before accepting payment. CNY 1,280 deliberately tests the gap between the observed budget bands. Its commercial rationale is a CNY 480 contribution per completed order under the following cost assumptions.

| Illustrative cost per completed portrait | CNY |
|---|---:|
| Artist time, digital proof and one revision | 450 |
| Frame, print and packaging | 150 |
| Shipping and customer support | 100 |
| Payment fees and allowance for remakes | 100 |
| **Total variable cost** | **800** |

Cap setup spending at **CNY 3,000** across samples, partner materials and the order page. At CNY 1,280, each fulfilled sale contributes CNY 480 (37.5%) before setup. Seven completed orders cover setup. Eight leave CNY 840 before general overhead and taxes. Include partner commissions, failed orders and additional refunds in the actual pilot ledger if incurred.

| Scenario at the same price | Cost per order | Contribution per order | Orders to cover setup | Balance after 8 orders |
|---|---:|---:|---:|---:|
| Lower production cost | 700 | 580 | 6 | +1,640 |
| Base case | 800 | 480 | 7 | +840 |
| More revisions and remakes | 1,000 | 280 | 11 | −760 |

All money figures are in CNY. At eight orders the maximum variable cost that covers setup is CNY 905 per order. If supplier quotes exceed that, simplify the frame or production process before offering the pilot. The [interactive calculator](https://helloaiden-ai.github.io/pet-loss-and-remembrance/#calculator) lets readers change these assumptions.

### A ten-week decision plan

1. **Weeks 1–2.** Get two production quotes and make two sample portraits with permission. Recruit two farewell providers willing to display the same sample and price without a referral commission. Use fictional cases to check whether owners can decline every optional item.
2. **Weeks 3–6.** Give each partner a unique QR code. Aim for 40 distinct people who voluntarily request and receive a written portrait quote, about 20 per partner. Record visits, quotes, paid orders, cancellations and reasons for declining. Keep survey contact details out of the sales process.
3. **Weeks 7–10.** Complete deliveries, reconcile actual costs and compare partners by contribution per quote. Count only delivered, paid orders net of cancellations and refunds. If fewer than 40 quotes are obtained, review partner traffic and placement before judging price.

**Expand to one more partner** only after at least 8 of the first 40 quotes become completed paid orders, at least 90% arrive on time, and actual contribution covers the setup budget. This is a management threshold for a second pilot, not a population conversion estimate.

**Revise the offer** if 5–7 orders close or if fulfillment misses the targets. Review declined quotes to separate price concerns from concerns about likeness, quality or timing. If price dominates, test an unframed version with a new cost sheet. If fewer than five close, pause expansion. Stop the affected process immediately after any unauthorized photo use, unwanted contact or report of sales pressure and investigate before resuming.

## 6. Usability checks before launch

I would start with a small, voluntary usability study using fictional pets and sample materials. Participants could pause or leave at any point. I would ask them to arrange care, choose or skip a ceremony, save a keepsake without starting reminders, and then find and remove their saved materials.

| Hypothesis | What to observe | What would change the design |
|---|---|---|
| Owners can arrange care without feeling pressed to buy a memorial. | Completion without a keepsake, unexpected fees and perceived pressure | If anyone thinks a purchase is required, separate the optional offer from the care steps. |
| People can keep a memory while controlling contact. | Whether people can predict the next message and find the reminder and deletion settings | Treat any unintended reminder opt-in as a design failure. |
| A specific product attracts voluntary interest. | Quote requests after a clear sample, full price and delivery date | If stated interest does not translate into requests, revisit the offer before estimating sales. |

These tests are proposed work. No prototype results, transactions or treatment effects are claimed.

## Methods and scope

The analysis uses unweighted counts, respondent-level multi-select indicators, Wilson 95% intervals for proportions and Newcombe 95% intervals for differences between disjoint groups. Differences use unrounded proportions. Intervals assume independent responses and cannot correct selection or recall bias. No multiple-comparison adjustment was applied. All contrasts are descriptive and exploratory.

[Data audit and definitions](data/README.md) · [Proportions](data/estimates.csv) · [Group differences](data/differences.csv) · [Analysis code](analysis/metrics.py)
