---
id: q-cost-of-intelligence
question: How fast is the cost of AI falling, and what does that make possible?
theme: t-adoption
status: open
state: accepted
weight: 0
depends_on: []
asked_by: []
search_terms: [llm inference cost, falling cost of ai, token price decline]
visibility: public
---

# How fast is the cost of AI falling, and what does that make possible?

The price of the same quality of answer keeps dropping. Uses that were too expensive last year
may not be now.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 7th of 31** (score 21): 6 separate speakers answer it; 2 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 16 web links (YouTube 9, Hacker News 7); discussed on the web in the year before it was researched.
- **Answered here by** 6 speakers: [[sp-gabe-goodhart]], [[sp-gagan-biyani]], [[sp-gary-marcus]], [[sp-lyn-alden]], [[sp-maddy]], [[sp-val-bercovici]].
- **On the web** (checked 2026-11-28): 16 relevant links: Hacker News 7, arXiv 0, YouTube 9. First seen Mar 2023, last seen Sep 2026.
- **Where it comes up most:** Hacker News (7), WEKA (1), bycloud (1), Napkin Compute (1).
- **What the links do:** 0 ask it, 12 discuss it, 4 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

## Answers

### Agrees

- [[v-6hQL9dbnNqA-03]] API bills that seem trivial in a demo grow huge at scale, so a locally served model with near-zero marginal cost per request can decide whether a product is viable or loses money per call. (sp-maddy)
- [[v-CkA1zF6QB-s-04]] Because building software is now cheaper than ever, a wave of new AI labs and fast-growing startups are fighting over engineers, so skilled, up-to-date engineers have plenty of options. (sp-gagan-biyani)
- [[v-YwVAutLjmxo-09]] Stability AI's founder predicts screen-based jobs will be replaceable by AI within two to three years at about $1,000 a year, with that cost falling tenfold each year toward $100. (unattributed)
- [[v-aI7XknJJC5Q-12]] Because every lab follows the same recipe, models became commodities and a price war cut the price per token by roughly a factor of 100. (unattributed)
- [[v-sf5g7ebcW0Y-02]] Local open models are attractive because they are simple to download, fully under your control, private and free, and can run on a laptop, your own server or cheaply rented cloud compute instead of a hosted API. (sp-gabe-goodhart)

### Adds nuance

- [[v-4e3Gd7CruCU-10]] Robots differ from software because building, maintaining and replacing them has real costs, so robotics will take longer to move GDP than people expect. (sp-lyn-alden)
- [[v-BTQhhj0NLe0-11]] AGI need not be conscious to be disruptive; being faster, cheaper than people and widely deployed is enough. (unattributed)
- [[v-MLSs8Asmthk-20]] Generating options has become so cheap that teams can build several prototypes or designs and compare them; the speaker sees the real tenfold gain there. (unattributed)
- [[v-aI7XknJJC5Q-13]] With Google, Anthropic and Chinese labs catching up, top models are converging into a commodity; falling prices help consumers but undermine the business case for huge GPU spending. (sp-gary-marcus)
- [[v-glttBBNorlQ-02]] What separates successful AI deployments from failed ones is often the per-token running cost: apps that are cheap to prototype can become unaffordable once deployed at scale. (sp-val-bercovici)
- [[v-glttBBNorlQ-03]] The economics of AI inference hinge on an old high-performance computing trade-off between spending compute and storing results in scarce fast memory. (sp-val-bercovici)
- [[v-glttBBNorlQ-04]] Demand for tokens from heavy coding-agent users outstrips supply, with developers willing to pay far more for unlimited usage than is currently offered. (sp-val-bercovici)
- [[v-glttBBNorlQ-05]] Optimizing prompt caching is presented as the main practical lever developers have to lower their token bills. (sp-val-bercovici)
- [[v-glttBBNorlQ-06]] For a major model lab the binding constraint is not what it charges per token but access to GPUs and the energy to run them. (unattributed)
- [[v-glttBBNorlQ-07]] The prefill step, processing the prompt before generating output, is described as the core bottleneck in inference, serious enough that Nvidia announced a chip dedicated to it well ahead of release. (sp-val-bercovici)
- [[v-glttBBNorlQ-08]] Even leading labs struggle to fund their ambitious plans month to month, and ordinary enterprises find it hard just to pay for consuming AI, let alone hosting it. (sp-val-bercovici)
- [[v-nT8pZWK8I4U-06]] Switching to a smaller model usually cuts cost by lowering the price per token, not the number of tokens used, so in a worked example a tenth of the rate gives a ninety percent cheaper bill. (unattributed)
- [[v-nT8pZWK8I4U-07]] Savings from a cheaper model are not guaranteed: retries, longer answers, escalations and self-hosting hardware all add cost, so the measure to track is cost per task completed successfully. (unattributed)

## Depended on by

- [[q-ai-investment-bubble]]
- [[q-long-context-vs-retrieval]]

## Where it's discussed on the web

Searched 2026-11-28 for: "llm inference cost", "falling cost of ai", "token price decline".

### Discussed

- [Uh oh, tokens are getting too expensive...](https://www.youtube.com/watch?v=c-kFj1avb5Y) (YouTube, Logically Answered, 349,661 views)
- [The Strange Economics of LLM Inference-as-a-Service](https://www.youtube.com/watch?v=xP1kjDOisVw) (YouTube, bycloud, 309,009 views)
- [Sam Altman says AI Usage Cost Falling 10x Every Year | Vantage with Palki Sharma | N18G](https://www.youtube.com/watch?v=ToKHfaNHzPA) (YouTube, Firstpost, 94,699 views)
- [AI Token Economics: Real Costs of Running Models in 2026](https://www.youtube.com/watch?v=glttBBNorlQ) (YouTube, WEKA, 1,867 views)
- [The Cost of Using AI is in Free Fall](https://www.youtube.com/watch?v=UjCgsF_oaSw) (YouTube, Nina Schick, 58 views)
- [AI tokens got cheaper, so why did the bill go up?](https://www.youtube.com/watch?v=6l1WdYBpmhw) (YouTube, Códigrafo, 8 views)
- [Arbitraging Down LLM Inference to the Cost of Electricity](https://news.ycombinator.com/item?id=45055726) (Hacker News, Aug 2025, 6 points)
- [Fable is $10/50. Opus 4.1 launched at $15/75](https://news.ycombinator.com/item?id=49649157) (Hacker News, Sep 2026, 3 points)
- and 4 more in `vault/research/q-cost-of-intelligence.yaml`

### Answered

- [Ben Cottier - Rising Cost of Evaluations, Falling Cost of Intelligence (Technical AI Policy)](https://www.youtube.com/watch?v=L88fk0qPWWA) (YouTube, FAR․AI, 249 views)
- [LLM Price Reductions explained in 9min..](https://www.youtube.com/watch?v=dkt9KW7ECCQ) (YouTube, Napkin Compute, 9 views)
- [Welcome to LLMflation – LLM inference cost is going down fast ⬇](https://news.ycombinator.com/item?id=42117867) (Hacker News, Nov 2024, 5 points)
- [LLM Inference Cost](https://news.ycombinator.com/item?id=42127598) (Hacker News, Nov 2024, 1 points)
<!-- catalog:generated:end -->
