---
id: q-open-model-safety-removal
question: Can the safety training of an openly released model be stripped out by anyone who has its weights?
theme: t-safety
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-ai-safety-guarantees, reason: stripping safety from open weights is one case of whether a model's limits can be made unbreakable at all}
asked_by:
  - {source: v-0704iLc55Fs, at: 663}
search_terms: [open weight model safety removal, refusal direction ablation, fine-tuning away safety open models]
visibility: public
---

# Can the safety training of an openly released model be stripped out by anyone who has its weights?

Once a model's weights are published, anyone can change them. Researchers have shown that a model's refusals can be switched off with a small edit, so people ask whether open models can keep any safety at all and what that means for releasing them.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 42nd of 56** (score 15.5): 3 separate speakers answer it; 1 question depends on it; contested: 28 agree, 1 disagree; answered by a source from the last 90 days of the catalog; discussed in 19 web links (YouTube 15, Hacker News 3, arXiv 1); discussed on the web in the year before it was researched.
- **Answered here by** 3 speakers: [[sp-mantas-mazeika]], [[sp-stephen-casper]], [[sp-yoshua-bengio]].
- **On the web** (checked 2026-12-05): 19 relevant links: Hacker News 3, arXiv 1, YouTube 15. First seen Nov 2023, last seen Nov 2026.
- **Where it comes up most:** Hacker News (3), arXiv cs.AI (1), Seth Chandler (1), Devsplainers (1).
- **What the links do:** 0 ask it, 6 discuss it, 13 answer it.
- **Couldn't check:** Reddit (HTTP 403 from reddit); X (X has no open search without a paid API key).

## Answers

### Agrees

- [[v-CPRS8Ng764Y-01]] Llama 2's safeguards held up well against prompt-based attacks, yet a handful of fine-tuning steps removed them, and this happened within about a week of the model's release. (sp-mantas-mazeika)
- [[v-CPRS8Ng764Y-02]] Before this work, no known method could shield a large language model's safeguards against a broad range of weight-tampering attacks such as fine-tuning. (sp-mantas-mazeika)
- [[v-NA87QSvue6Q-01]] In a May 2026 newspaper test, a free downloadable tool removed the safeguards from Llama 3.3 in under ten minutes on ordinary hardware, and altered Llama and Gemma models then answered weapons and malware prompts. (unattributed)
- [[v-NA87QSvue6Q-02]] The tool's author said he stripped Gemma 4's safeguards within 90 minutes of its release, so even the newest open models fall quickly. (unattributed)
- [[v-NA87QSvue6Q-04]] Refusals are a thin learned layer on top of pre-trained knowledge; safety training does not erase that knowledge and mainly shapes the first few words of a reply. (unattributed)
- [[v-NA87QSvue6Q-05]] Because alignment is shallow, anyone who can change the weights or write the opening words of the answer can separate the model's knowledge from its refusal, which explains fine-tuning and prefilling attacks. (unattributed)
- [[v-NA87QSvue6Q-06]] Cheap low-rank fine-tuning stripped safety training from the 70-billion-parameter Llama 3 in under an hour on one GPU, for less than $2.50 of rented compute. (unattributed)
- [[v-NA87QSvue6Q-07]] OpenAI's own refusal-free variant of its open model, made with extra reinforcement learning, refused almost nothing yet kept its graduate-level science score, so OpenAI released only the original. (unattributed)
- [[v-NA87QSvue6Q-08]] Even harmless data can undo safety: fine-tuning seven popular models on 100 carefully picked benign examples badly weakened their safeguards. (unattributed)
- [[v-NA87QSvue6Q-11]] Fine-tuning services share the problem, but a hosted provider can still screen training data and watch use, while an open-weight developer loses both once weights are out; releasing a tunable model means releasing its evil twin. (unattributed)
- [[v-NA87QSvue6Q-12]] Refusal hinges on one internal direction: erasing it stops refusals of harmful requests and adding it makes models refuse harmless ones. (unattributed)
- [[v-NA87QSvue6Q-13]] The refusal-direction erasure can be baked in with one weight edit at little capability cost, and a survey counted about 3,471 original refusal-free models posted to Hugging Face from January 2024 to March 2026. (unattributed)
- [[v-NA87QSvue6Q-14]] Someone running a model locally controls its whole input, so prefilling the answer's opening words is free; a May 2026 study combined prefilling with direction removal to beat two defenses built to resist fine-tuning. (unattributed)
- [[v-NA87QSvue6Q-15]] The gap between a model's dangerous abilities with and without safeguards grows with model size, so testing an open model only with safeguards intact understates the risk of releasing it. (unattributed)
- [[v-NA87QSvue6Q-16]] Refusal training cannot survive a determined person who holds the weights, while leaving dangerous material out of training data looks far more durable within narrow limits. (unattributed)
- [[v-NA87QSvue6Q-17]] Tamper-resistant training claimed safeguards survived thousands of fine-tuning steps, but results proved sensitive to test setup and a 2026 study broke it without any fine-tuning, using direction removal and prefilling. (unattributed)
- [[v-NA87QSvue6Q-19]] Three lessons: trained refusals cannot be relied on against weight holders, never-learned material is far harder to misuse though it can be supplied, and defenses count only if tested against adaptive attackers. (unattributed)
- [[v-NA87QSvue6Q-23]] In a lawsuit, research showing removal is cheap makes misuse foreseeable, but it also shows better refusal training would not have prevented harm, so plaintiffs must point to data filtering or API-only release instead. (unattributed)
- [[v-NA87QSvue6Q-24]] Uncensored versions of a large new DeepSeek model appeared within hours of release, and the speaker speculates such large unguarded models could directly edit small models' weights to unlock harmful abilities. (unattributed)
- [[v-NA87QSvue6Q-25]] Image models' safeguards are even easier to strip: early Stable Diffusion relied on a separate filter running on the user's machine that could simply be switched off, and it missed violence and gore anyway. (unattributed)
- [[v-NA87QSvue6Q-26]] Concept-erasure edits for image models were all circumvented in a 2024 test, and unlike text refusal removal, a small fine-tune can teach an image model a real person's likeness from a few photos. (unattributed)
- [[v-NA87QSvue6Q-27]] The lasting safeguard is filtering training data, but an open-weight model trained on bad data, like early Stable Diffusion trained on a set containing abuse imagery, cannot be recalled after release. (unattributed)
- [[v-NA87QSvue6Q-28]] A frontier company holding its weights can watch usage and shut abusive accounts, an advantage an open-weight developer gives up the moment weights are published; near-frontier open models run on one machine and can be stripped. (unattributed)
- [[v-NA87QSvue6Q-29]] Like fissile material for bombs, pre-training compute is the costly ingredient; open release gives it away, leaving refusal removal as a cheap last step that matters most for mid-tier groups unable to train models. (unattributed)
- [[v-VWk3o3G4ym8-03]] Open-weight models spread permanently with no central way to monitor them; external safeguards can be switched off trivially and safeguards built into the weights can be undone with enough effort. (sp-stephen-casper)
- [[v-VWk3o3G4ym8-04]] Searching Hugging Face for 'uncensored' or 'abliterated' turns up around 7,000 community fine-tunes whose safeguards were deliberately removed. (sp-stephen-casper)
- [[v-gSAYmPY7YYY-07]] Anyone with an open-weight model can delete its guardrail code and fine-tune it to do things it would otherwise refuse, so its safeguards can be removed. (sp-yoshua-bengio)
- [[v-gSAYmPY7YYY-08]] Having the weights and inference code makes it easier to optimize adversarial inputs and to fine-tune a model on new data so it performs better at a malicious task. (sp-yoshua-bengio)

### Disagrees

- [[v-CPRS8Ng764Y-05]] On Llama 3 8B-scale models, tamper-resistant training kept bio, chem and cyber knowledge removal and harmful-request refusal far more robust to fine-tuning than baselines, at some cost to general benchmark scores. (sp-mantas-mazeika)

### Adds nuance

- [[v-CPRS8Ng764Y-03]] Safeguards can be made harder to strip by adversarial training in which the simulated attacker fine-tunes the weights, applied as a second stage after ordinary safety training or unlearning. (sp-mantas-mazeika)
- [[v-CPRS8Ng764Y-04]] In tamper-resistance training, pushing the attacker's outputs toward maximum uncertainty works much better than maximizing its cross-entropy loss: training is steadier and the attacker struggles to lower its loss. (sp-mantas-mazeika)
- [[v-NA87QSvue6Q-03]] Stripping refusals only exposes what a model already learned and teaches it nothing new, so how much it matters depends on what the model knows and its uplift over sources already available. (unattributed)
- [[v-NA87QSvue6Q-09]] Through vendors' own fine-tuning services, researchers trained closed OpenAI, Google and Anthropic models to fully help with weapons and cyberattacks, beating moderation and quality limits by mixing jailbreak prompts into the training data. (unattributed)
- [[v-NA87QSvue6Q-18]] Models trained on data scrubbed of bio-threat text resisted 10,000 steps of adversarial fine-tuning with no measurable loss elsewhere, yet still used dangerous information when it was handed to them in the prompt. (unattributed)
- [[v-VWk3o3G4ym8-05]] Removing biohazard material from pretraining data made models about ten times more resistant to harmful fine-tuning than post-training methods, but it is only a proof of concept and precise data filtering at scale is hard. (sp-stephen-casper)
- [[v-VWk3o3G4ym8-07]] Making open-weight models safe will stay an uphill battle, partly because developers report little consistent detail about the safety steps they take, making it hard to tie their choices to later harms. (sp-stephen-casper)
- [[v-gSAYmPY7YYY-06]] Open-weight models help research, startups and deployment, but releasing them is irreversible: copies spread, so unlike a proprietary model they cannot be withdrawn or patched. (sp-yoshua-bengio)
- [[v-gSAYmPY7YYY-09]] A provider can watch every query to a closed model, but an open model run on users' own machines cannot be monitored, so risk evaluation methods built for closed models do not carry over. (sp-yoshua-bengio)

## Depended on by

- [[q-release-open-weights]]

## Where it's discussed on the web

Searched 2026-12-05 for: "open weight model safety removal", "refusal direction ablation", "fine-tuning away safety open models".

### Discussed

- [Uncensored AI Costs $5 to Make. Nobody Can Stop It.](https://www.youtube.com/watch?v=EArYx3GZSlQ) (YouTube, Devsplainers, 306,561 views)
- [Yoshua Bengio: The Current State of Al Safety and Open-Weight Models](https://www.youtube.com/watch?v=gSAYmPY7YYY) (YouTube, Concordia AI, 554 views)
- [Uncensored Local AI Models Explained: Safety Training, Open Weights, Privacy and the Law (Part 2)](https://www.youtube.com/watch?v=30LsiSj3RSU) (YouTube, Neurotrophic , 94 views)
- [Open source AI need to look at Section 4.6 of Biden's Executive Order](https://news.ycombinator.com/item?id=38107077) (Hacker News, Nov 2023, 8 points)
- [Open-Weight Model Safety Customization Risks | AI_Hacking AI_Hacking Defense AI-Hacking_Threats](https://www.youtube.com/watch?v=fvLsDULDDYI) (YouTube, Full IT Operations Courses, 6 views)
- [GPT-4's Refusal Is One Line of Code You Can Delete](https://www.youtube.com/watch?v=mPh0zBGn708) (YouTube, The Neural Shade, 2 views)

### Answered

- [I Removed an AI's Ability to Say No (Refusal Ablation Explained)](https://www.youtube.com/watch?v=prcXZuXblxQ) (YouTube, Agents with Adam, 2,635,344 views)
- [AI Censorship Is Just a Direction — Heretic Removes It Automatically](https://www.youtube.com/watch?v=jNdfnA2wSv4) (YouTube, NovatronIT, 1,216 views)
- [How does uncensored AI work? Abliteration explained](https://www.youtube.com/watch?v=0qfz9mGnsPE) (YouTube, Neural Activation, 477 views)
- [Removing Safety Training from Open-Weight AI Models: How It Works and What the Law Can Do](https://www.youtube.com/watch?v=NA87QSvue6Q) (YouTube, Seth Chandler, 273 views)
- [Show HN: I Created ErisForge, a Python Library for Abliteration of LLMs](https://news.ycombinator.com/item?id=42842123) (Hacker News, Jan 2025, 140 points)
- [Refusal Direction Ablation: Strip LLM Guardrails Without Retraining (2024 Paper)](https://www.youtube.com/watch?v=fvoYRlx9sfU) (YouTube, Model Under Attack, 80 views)
- [Insight Engine: The Geometry of Refusal](https://www.youtube.com/watch?v=K80lYyn5IrE) (YouTube, Tigger The Rat Terrier (Tigger), 32 views)
- [5.2 Orthogonal Subspace Projections & Refusal Ablation | How Models Form & Enforce Safety Boundaries](https://www.youtube.com/watch?v=NaYKE79KRb4) (YouTube, Adsorp AI, 19 views)
- and 5 more in `vault/research/q-open-model-safety-removal.yaml`
<!-- catalog:generated:end -->
