---
id: q-small-local-models
question: When is a small model run on your own machine good enough?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/practitioner]
depends_on:
  - {id: q-what-counts-as-eval, reason: good enough is only knowable with an eval for your task}
  - {id: q-open-models-catch-up, reason: 'the models people run on their own machines are openly released ones, so whether they are good enough rests on how close open models come to the best closed ones'}
asked_by: []
search_terms: [local llm, small language models, running llms locally]
visibility: public
---

# When is a small model run on your own machine good enough?

Local models are private and cheap to run, but smaller. For which jobs is that trade worth it?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 36th of 59** (score 22): 8 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 26 web links (arXiv 13, YouTube 7, Hacker News 6); discussed on the web in the year before it was researched.
- **Answered here by** 8 speakers: [[sp-chelsea-finn]], [[sp-gabe-goodhart]], [[sp-joel-niklaus]], [[sp-leonie-monigatti]], [[sp-loubna-ben-allal]], [[sp-maddy]], [[sp-ofir-press]], [[sp-robert-mchardy]].
- **On the web** (checked 2026-11-28): 26 relevant links: Hacker News 6, arXiv 13, YouTube 7. First seen Jul 2023, last seen Aug 2026.
- **Where it comes up most:** arXiv cs.CL (7), Hacker News (6), arXiv cs.LG (2), arXiv cs.SE (1).
- **What the links do:** 0 ask it, 13 discuss it, 13 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-small-language-model|small model]] (term) · [[c-local-inference|run on your own machine]] (method)

## Answers

### Agrees

- [[v-6hQL9dbnNqA-01]] Running AI on your own machine is worth it less for saving money than for data control, working without the cloud, and better economics when an app makes thousands or millions of requests. (sp-maddy)
- [[v-6hQL9dbnNqA-02]] Cloud APIs leave you exposed to per-token charges and provider price or policy changes, and in healthcare, finance or law sending data to an outside model brings privacy, residency and compliance burdens. (sp-maddy)
- [[v-6hQL9dbnNqA-03]] API bills that seem trivial in a demo grow huge at scale, so a locally served model with near-zero marginal cost per request can decide whether a product is viable or loses money per call. (sp-maddy)
- [[v-6hQL9dbnNqA-04]] Local AI is in demand now because open models became small yet capable; for example a 12-billion-parameter multimodal Gemma 4 model runs on laptops with about 16 GB of memory. (sp-maddy)
- [[v-6hQL9dbnNqA-05]] Consumer hardware has caught up, with laptops offering up to 128 GB of unified memory and desktop GPUs 32 GB of VRAM, and setup has shrunk from dependency battles to a single command or download. (sp-maddy)
- [[v-AjmdDy7Rzx0-17]] Small models have leapt forward: Llama 3.2 1B roughly matches the prior year's Llama 2 13B on the human-voted arena, and 3B models now beat older 33B models on MMLU. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-18]] A 3.8-billion-parameter model can be chatted with on an iPhone at acceptable latency through apps that load models from Hugging Face. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-20]] Training small models far longer pays off: Llama 3 8B saw 15 trillion tokens versus 1 trillion for the first Llama, worth it because training is paid once while inference costs continue. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-22]] A small model trained on 11 trillion tokens, versus 1 trillion for its predecessor, kept improving without plateauing, and a 0.5B vision model gives up little against its 2B sibling. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-23]] Small models run fast on laptops and phones, keeping data local for privacy, and when fine-tuned on a task like text extraction they come close to much larger models. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-24]] Instead of fine-tuning a small model for extraction, structured generation can force its output to follow a JSON schema, for example turning a free-text complaint into a formatted GitHub issue in the browser. (sp-loubna-ben-allal)
- [[v-AjmdDy7Rzx0-25]] Companies often default to large models, but on many tasks a fine-tuned small model is already decent, so paying much more for a few points of accuracy is unnecessary. (sp-loubna-ben-allal)
- [[v-bKdc0vpezw8-19]] A 1B generator produced rephrased data at least as good as a model nearly 30 times larger, though this was measured with a small 1.7B student model. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-20]] Rephrasing low-quality web text gave only slightly worse results than rephrasing high-quality text, and using bigger generator models did not improve the low-quality case. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-21]] Since larger generators bring no better pre-training data, a 1B rephraser wins on cost: it can produce far more data for the same compute than a 27B one. (sp-joel-niklaus)
- [[v-bKdc0vpezw8-30]] Small generators dominate the cost-quality frontier: one rephrasing run with a large model cost about a GPU-year and still did worse than a week-long run with a small model. (unattributed)
- [[v-bKdc0vpezw8-34]] Restyling a document into a template involves little unknown, so it suits a small model; fine-tuning a tiny generator for rephrasing is a promising, untested direction. (unattributed)
- [[v-nT8pZWK8I4U-02]] With equal numeric precision, a model with fewer parameters needs less memory for its weights, which depending on setup can bring quicker replies and cheaper operation. (unattributed)
- [[v-nT8pZWK8I4U-04]] Small models suit support teams with repetitive requests, offline mobile apps, field crews with patchy connectivity, and banks or hospitals processing sensitive documents in controlled settings. (unattributed)
- [[v-sf5g7ebcW0Y-02]] Local open models are attractive because they are simple to download, fully under your control, private and free, and can run on a laptop, your own server or cheaply rented cloud compute instead of a hosted API. (sp-gabe-goodhart)

### Adds nuance

- [[v-6hQL9dbnNqA-06]] At a similar memory budget, a bigger model that is moderately quantized often beats a smaller one kept at full precision; memory decides whether a model fits, while compute and bandwidth decide its speed. (sp-maddy)
- [[v-6hQL9dbnNqA-07]] On a 16 GB machine a 12 to 14 billion parameter model is a sweet spot good enough for much everyday work, while 24 to 32 GB opens up quantized 20 to 30 billion parameter models. (sp-maddy)
- [[v-6hQL9dbnNqA-09]] Home-run models generally fall short of frontier cloud models on the hardest problems and run slowly as they grow, so local AI suits private data, offline use, simple scripts and high-volume per-token work, not sprawling hard tasks. (sp-maddy)
- [[v-AjmdDy7Rzx0-21]] For an on-device 3B model, Apple found pruning then distilling from a larger model worked much better than training from scratch; for sub-1B models, more depth beats more width. (sp-loubna-ben-allal)
- [[v-KhYifX22yhE-09]] Their 33-billion-parameter open-weight model is claimed to be among the most competitive for its size, especially at agentic coding. (sp-robert-mchardy)
- [[v-Q15rhEWZPQ4-15]] Production models are deliberately trained on far more tokens than compute-optimal because most lab compute goes to research and serving, so small capable models that are cheap to run beat bigger ones. (unattributed)
- [[v-bKdc0vpezw8-33]] Larger student models can tell good generated data from bad: with 2.9B and 6.2B students, bigger generators like 12B helped, whereas small students squash the differences between generators. (sp-joel-niklaus)
- [[v-cRZNwgvcWUg-22]] Even in constrained settings like an offline operating room with a weak GPU, open robot models can still run locally on a workstation, though large models get hard to use there. (sp-chelsea-finn)
- [[v-kwSVtQ7dziU-17]] Expect more specialised models: smaller ones that keep a competent cognitive core but focus on a domain, such as Lean mathematics, gaining speed and efficiency on that task. (unattributed)
- [[v-nT8pZWK8I4U-01]] A small language model is defined by having fewer learned parameters, not by giving shorter answers, and there is no agreed size threshold; some, like a few-billion-parameter model, are built to run on phones and laptops. (unattributed)
- [[v-nT8pZWK8I4U-03]] Being small does not make a model specialized or accurate by default, so it must be tested on real inputs, including messy and confusing ones, before trusting it. (unattributed)
- [[v-nT8pZWK8I4U-05]] A smaller model is not inherently more secure: security comes from how it is deployed, access controls and data handling, and small size only makes running it locally more practical. (unattributed)
- [[v-nT8pZWK8I4U-06]] Switching to a smaller model usually cuts cost by lowering the price per token, not the number of tokens used, so in a worked example a tenth of the rate gives a ninety percent cheaper bill. (unattributed)
- [[v-nT8pZWK8I4U-07]] Savings from a cheaper model are not guaranteed: retries, longer answers, escalations and self-hosting hardware all add cost, so the measure to track is cost per task completed successfully. (unattributed)
- [[v-nT8pZWK8I4U-08]] A practical setup sends routine requests to a small model and escalates hard, tangled cases to a stronger model or a human, but the routing itself needs careful testing. (unattributed)
- [[v-nT8pZWK8I4U-09]] Instead of reaching for the biggest model, pick the one that does the job reliably by comparing accuracy, speed and total cost on representative tasks, remembering that a confident answer is not necessarily a correct one. (unattributed)
- [[v-sf5g7ebcW0Y-03]] Small open models on commodity hardware work well until they fail: quantization can trap them in reasoning loops, they run out of context, or they are simply too small for the task, so validation and orchestration guardrails are needed. (sp-gabe-goodhart)
- [[v-sf5g7ebcW0Y-04]] Even with guardrails, some jobs still need a very large frontier model too big to run yourself, so the aim is to offload those tasks to it while keeping the rest on smaller models without heavy configuration work. (sp-gabe-goodhart)
- [[v-sf5g7ebcW0Y-05]] A hybrid setup can let a frontier model drive the main agent while local models handle speech-to-text on the device and a private workflow, so audio and private data never reach the frontier model. (sp-gabe-goodhart)
- [[v-ubwAgxjEV1A-05]] A saturated benchmark stays useful for a long time, because after frontier models top it the competition moves to medium-sized and then small models, such as a 28B model scoring 60 to 70 percent. (sp-ofir-press)
- [[v-ynJyIKwjonM-14]] Elastic's internal testing found a stronger model greatly cut errors in filling tool parameters for general-purpose search tools, though even a strong model still makes some mistakes. (sp-leonie-monigatti)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-11-28 for: "local llm", "small language models", "running llms locally".

### Discussed

- [Everything You Know About Local AI is OUTDATED](https://www.youtube.com/watch?v=6hQL9dbnNqA) (YouTube, Maddy Zhang, 249,771 views)
- [We Just Hit the Local LLM Tipping Point (colibrì)](https://www.youtube.com/watch?v=SxkzFmn4Ww8) (YouTube, The Coding Gopher, 25,502 views)
- [Small Language Models Explained: The Future of Business Transformation](https://www.youtube.com/watch?v=C4mcQ3gAUNg) (YouTube, Ragnar Pitla (Rbuild.ai-PPM-Microsoft), 23,961 views)
- [Can a Local LLM Actually Replace Claude or Codex for Coding?](https://www.youtube.com/watch?v=uefMWJ1GBWg) (YouTube, Kai, 15,503 views)
- [What are SMALL Language Models (And Why They're BETTER Than LLMs)](https://www.youtube.com/watch?v=OTTut7UpuKU) (YouTube, Veronica - Hey AI , 11,730 views)
- [Building a fully local LLM voice assistant to control my smart home](https://news.ycombinator.com/item?id=38985152) (Hacker News, Jan 2024, 699 points)
- [Why your local LLM feels dumber than it is](https://news.ycombinator.com/item?id=49402232) (Hacker News, Aug 2026, 511 points)
- [Experimenting with Local LLMs on macOS](https://news.ycombinator.com/item?id=45168953) (Hacker News, Sep 2025, 388 points)
- and 5 more in `vault/research/q-small-local-models.yaml`

### Answered

- [Small vs. Large AI Models: Trade-offs & Use Cases Explained](https://www.youtube.com/watch?v=0Wwn5IEqFcg) (YouTube, IBM Technology, 80,088 views)
- [Large Language Models on Small Resource-Constrained Systems: Performance Characterization, Analysis and Trade-offs](https://arxiv.org/abs/2412.15352v1) (arXiv, arXiv cs.LG, Dec 2024)
- [Case Study: Fine-tuning Small Language Models for Accurate and Private CWE Detection in Python Code](https://arxiv.org/abs/2504.16584v1) (arXiv, arXiv cs.CR, Apr 2025)
- [Small but Significant: On the Promise of Small Language Models for Accessible AIED](https://arxiv.org/abs/2505.08588v1) (arXiv, arXiv cs.CL, May 2025)
- [MedOrchestra: A Hybrid Cloud-Local LLM Approach for Clinical Data Interpretation](https://arxiv.org/abs/2505.23806v1) (arXiv, arXiv cs.CL, May 2025)
- [SLM-Bench: A Comprehensive Benchmark of Small Language Models on Environmental Impacts--Extended Version](https://arxiv.org/abs/2508.15478v2) (arXiv, arXiv cs.CL, Aug 2025)
- [Democratizing AI Development: Local LLM Deployment for India's Developer Ecosystem in the Era of Tokenized APIs](https://arxiv.org/abs/2508.16684v1) (arXiv, arXiv cs.SE, Aug 2025)
- [Bench360: Benchmarking Local LLM Inference from 360 Degrees](https://arxiv.org/abs/2511.16682v2) (arXiv, arXiv cs.CL, Nov 2025)
- and 5 more in `vault/research/q-small-local-models.yaml`
<!-- catalog:generated:end -->
