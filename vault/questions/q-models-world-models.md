---
id: q-models-world-models
question: Do language models build an inner model of the world, and do they need one?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on: []
asked_by:
  - {source: v-aI7XknJJC5Q, at: 3227}
search_terms: [do llms have world models, llm world model debate, language models understanding vs pattern matching]
visibility: public
---

# Do language models build an inner model of the world, and do they need one?

Some researchers say models already hold a working picture of how the world behaves; others point to their basic mistakes as signs they only match patterns. The answer bears on what bigger models can and cannot fix.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 11th of 59** (score 40): 11 separate speakers answer it; contested: 36 agree, 6 disagree; answered by a source from the last 90 days of the catalog; discussed in 23 web links (YouTube 21, Hacker News 2); discussed on the web in the year before it was researched.
- **Answered here by** 11 speakers: [[sp-alex-lebrun]], [[sp-chelsea-finn]], [[sp-david-chalmers]], [[sp-david-louapre]], [[sp-francois-chollet]], [[sp-josh-batson]], [[sp-neel-nanda]], [[sp-richard-sutton]], [[sp-sergey-levine]], [[sp-will-brown]], [[sp-yann-lecun]].
- **On the web** (checked 2026-12-02): 23 relevant links: Hacker News 2, arXiv 0, YouTube 21. First seen Jan 2026, last seen Nov 2026.
- **Where it comes up most:** Hacker News (2), Engineering Visualized (1), Neural Activation (1), Enkay Studio  (1).
- **What the links do:** 1 ask it, 21 discuss it, 1 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-language-model|language models]] (term)

## Answers

### Agrees

- [[v--BcuCmf00_Y-12]] Being trained only to minimize text prediction error does not limit what a model represents; like fitness maximization in evolution, it can produce deep models of the world. (sp-david-chalmers)
- [[v-0704iLc55Fs-07]] A tiny model trained on clock arithmetic learned on its own to add hours as rotations around a circle, an algorithm that could be read back out of its weights. (sp-neel-nanda)
- [[v-21EYKqUsPfg-02]] The interviewer argues that predicting trillions of tokens of internet text forces a model to build a world model, and that LLMs hold the strongest world models AI has produced so far. (unattributed)
- [[v-21EYKqUsPfg-30]] An agent's transition model of the world is learned richly from everything it senses after acting, not from reward, which is only a small though crucial part of it. (sp-richard-sutton)
- [[v-72Xj8k5WQX4-04]] The speaker holds that intelligence requires grounding in the physical world, against philosophers and language researchers who think text alone can suffice. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-09]] Reaching human-level intelligence by scaling LLMs, adding synthetic data or post-training tricks such as reinforcement learning is impossible, in the speaker's view. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-10]] An LLM's training text is about 10^14 bytes, some 400,000 years of reading, roughly what a four-year-old takes in through vision, so training only on text will not yield humanlike intelligence. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-11]] A stronger design than fixed forward passes searches at inference time for an action sequence whose outcome, predicted by an internal world model, best meets a task objective; it needs a world model. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-20]] Learned world models are needed to control complex systems, such as chemical plants, patients or robots interacting with the real world, whose dynamics cannot be written down as a few equations. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-22]] A world model trained on DINO image features can drive a planner that reaches goal configurations in a simulated environment with complex dynamics in under 25 steps. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-23]] V-JEPA's internal prediction error jumps when it is shown physically impossible events, such as a thrown ball vanishing, showing a self-supervised system picked up some common sense. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-24]] A small head trained on V-JEPA representations estimates depth from one image very well, suggesting filling in masked video in representation space teaches a system that the world is three-dimensional. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-27]] LLMs are helpless on high-dimensional, continuous, noisy problems such as robotics and industrial process control, so physical AI needs approaches other than LLMs or generative models. (sp-yann-lecun)
- [[v-AQv3qRCG6Gw-17]] Training a model to predict the tokens an environment will return gives it a native world model of that environment, helping it navigate adaptively and absorb new information, not just refine skills. (sp-will-brown)
- [[v-MKNbDYlFCFA-02]] LLMs excel at language-first, discrete tasks like maths, coding and information retrieval, but do poorly whenever a task is not language-first, as in robotics, healthcare or industry. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-03]] A world model learns straight from sensor data about the real world, as a baby does by seeing and touching, instead of from tens of trillions of text tokens. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-04]] Language models alone will not reach general intelligence; to be truly useful they need real-world experience, just as doctors need years of residency beyond book learning. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-05]] World models do not replace LLMs but complement them; being very smart takes both language learning and learning from the world. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-06]] LLMs only repeat words about the physical world, a weak proxy for experience, as shown when many advised walking to a car wash 100 metres away instead of driving the car there. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-09]] Video is extremely dense data: a four-year-old's eyes take in about 10^15 bytes over 16,000 waking hours, more than all LLM training text, so world models are trained mainly on video. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-11]] Because a world model builds a more deterministic internal picture of the world, it should allow accurate longer-term planning and unlock agent automation in industries that cannot tolerate mistakes. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-12]] World models are a decade-old idea that began working about a year ago with JEPA self-supervised training, putting them roughly where transformers stood in 2018 before being scaled. (sp-alex-lebrun)
- [[v-MKNbDYlFCFA-16]] World models and LLMs will work in tandem like brain regions: language areas handle speech while the prefrontal cortex models the world, and people with damaged language areas still act intelligently. (sp-alex-lebrun)
- [[v-fGKNUvivvnc-01]] Next-word prediction is deceptively simple: to predict hard tokens, such as the result after an equals sign, a model must compute the answer itself and reason about the process that produced the text. (unattributed)
- [[v-fGKNUvivvnc-02]] Just as evolution's goal of reproduction gave humans plans, concepts and goals, the next-word objective shapes models to develop intermediate goals and abstractions; the model need not see itself as predicting words. (unattributed)
- [[v-fGKNUvivvnc-03]] Interpretability researchers aim to map a model's answer as a flowchart of concepts it passes through, from words and objects up to goals, emotional states and models of what the user is thinking. (unattributed)
- [[v-fGKNUvivvnc-04]] Rather than guessing which concepts a model holds, hypothesis-free methods surface the abstractions it actually uses, and these often turn out surprising or odd from a human point of view. (unattributed)
- [[v-fGKNUvivvnc-05]] Claude's Golden Gate Bridge feature fires for the name, for a drive from San Francisco to Marin and for a picture of the bridge, showing a robust concept rather than word autocompletion. (sp-josh-batson)
- [[v-fGKNUvivvnc-06]] One addition circuit for numbers ending in 6 and 9 also fires when inferring a journal volume's year from its founding date, showing the model reuses general computation instead of memorizing each fact. (unattributed)
- [[v-fGKNUvivvnc-07]] In larger models, concepts such as 'big' are shared across French, English and Japanese, a language-independent space of thought, while small models kept separate representations per language. (unattributed)
- [[v-fGKNUvivvnc-19]] When writing a rhyming couplet the model picks the rhyme word before the second line; swapping that planned word for 'green' makes it write a different line that coherently ends in green. (unattributed)
- [[v-fGKNUvivvnc-20]] For the capital of the state containing Dallas, the model internally represents Texas; replacing that concept with California or the Byzantine Empire yields Sacramento or Constantinople, showing real intermediate steps. (unattributed)
- [[v-fGKNUvivvnc-26]] A chat model fills in a transcript for an assistant character; to predict that character well it must model the character's thought process, so 'thinking' is a functional claim, likely done differently than in brains. (unattributed)
- [[v-ot_xLPW13cM-53]] Imitating the vast record of human language yields systems with broad knowledge and internal reasoning, because good imitation requires them; imitating only music videos would not. (unattributed)
- [[v-qLgGYhZJkVs-06]] Robots can think in images instead of words: imagining a picture of progress toward the goal makes the right action easier, helped by image generators pretrained on internet data. (sp-sergey-levine)
- [[v-qLgGYhZJkVs-07]] A large vision-language-action model that builds a lightweight world model into its decisions reasons in language and images before acting, and could operate an air fryer it was never trained on. (sp-sergey-levine)

### Disagrees

- [[v-21EYKqUsPfg-01]] Reinforcement learning is the basic form of AI because it is about understanding one's world, whereas large language models copy what people do instead of working out what to do. (sp-richard-sutton)
- [[v-21EYKqUsPfg-03]] Imitating what people say does not amount to modelling the world; LLMs copy beings that have world models without having one themselves, since a world model would let you predict outcomes. (sp-richard-sutton)
- [[v-21EYKqUsPfg-04]] LLMs can forecast what a person would say but not what will actually happen; following Turing, the goal should be a machine that learns from the experience of acting and seeing results. (sp-richard-sutton)
- [[v-21EYKqUsPfg-08]] World modelling has ground truth because you forecast an outcome and then observe it, but LLMs make no real forecast of how a conversation partner or the world will respond. (unattributed)
- [[v-21EYKqUsPfg-10]] Next-token prediction forecasts the model's own output, not what the world will return in response, so LLMs are never surprised by events and do not change when something unexpected happens. (sp-richard-sutton)
- [[v-72Xj8k5WQX4-16]] Video generators need only output one plausible clip rather than represent every possible future, and the evidence suggests they do not actually understand the world. (sp-yann-lecun)

### Adds nuance

- [[v-21EYKqUsPfg-13]] Math is unlike the physical world: proving theorems is computation close to planning, so a proof goal works, whereas empirical consequences in the world must be learned. (sp-richard-sutton)
- [[v-72Xj8k5WQX4-01]] Today's machine learning falls far short of humans and animals, who pick up new tasks from a handful of trials, handle unseen tasks zero-shot and have physical common sense. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-02]] Per Moravec's paradox, language is easy compared with the messy, continuous, high-dimensional, noisy data of the real world, which current AI techniques handle poorly. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-03]] Teenagers learn to drive in hours, yet millions of hours of human driving data have not let imitation-trained cars reach level 5; consumer cars sit at level 2 or 3 and robotaxis are heavily engineered. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-05]] Intelligence is neither a store of declarative knowledge, which is mainly what makes LLMs useful, nor a set of skills, since any one task can be cracked with enough resources. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-07]] Learning machines can already work out that the world is three-dimensional just by passively watching videos, much as infants infer depth from parallax. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-08]] Violation-of-expectation tests, used by psychologists on infants, can also check whether a machine learning system has acquired common sense about the physical world. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-12]] A planner that optimizes guardrail objectives alongside the task objective at every step can be intrinsically safe, which an LLM is not. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-15]] Predicting missing pieces works for text because the vocabulary is finite, but predicting video at the pixel level fails since countless futures are plausible, so the learned representations are poor. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-17]] A joint embedding predictive architecture predicts in representation space instead of reconstructing every detail, letting it discard unpredictable information and make more abstract predictions. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-18]] The best self-supervised image and video representation systems all use joint embedding; none relies on reconstructing the input. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-19]] World models should work in an abstract space, not act as simulators, digital twins or generative video systems; video generators labelled world models are not world models. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-21]] Action-conditioned world models trained with SIGReg on a single GPU already plan simple simulated robot tasks decently, though the method still needs scaling up. (sp-yann-lecun)
- [[v-72Xj8k5WQX4-25]] Researchers, especially in academia, should drop generative models and LLM work in favor of joint embedding architectures and energy-based models if they care about intelligence. (sp-yann-lecun)
- [[v-G85qi0_17YE-06]] Like patterns of activity in brain imaging, language models represent concepts such as car, tree or dog as directions in their high-dimensional activation space rather than as single neurons. (sp-david-louapre)
- [[v-MKNbDYlFCFA-01]] Framing LLMs against world models is a false contest staged for drama; the two can coexist, cooperate, and either might eventually grow out of the other. (unattributed)
- [[v-MKNbDYlFCFA-14]] The first world-model products will likely be video understanding, since today's practice of tokenizing video frame by frame only works for very simple applications. (sp-alex-lebrun)
- [[v-a8-QsBHoH94-14]] World-model objectives fit into robot action models, for example predicting a subgoal image before the action, but world models trained on successful demos may imagine success for actions that would fail. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-17]] Combining concepts never seen together, like an avocado chair, suggests a model has some conceptual grasp of each concept and does not need training data covering every combination. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-27]] Letting the robot model imagine a future subgoal image gave a measurable gain in shirt folding, yet the model did surprisingly well without it, so imagination may not be essential. (sp-chelsea-finn)
- [[v-k2ZLQC8P7dc-19]] Humans generalize well to novelty because they build symbolic, causal models of their surroundings made of objects, agents and relations, which resembles program synthesis. (sp-francois-chollet)
- [[v-ot_xLPW13cM-52]] AI may return to treating natural language as just an interface over a separate system where knowledge, reasoning and planning live, rather than the language model being the AI. (unattributed)
- [[v-qLgGYhZJkVs-09]] Robot thinking need not be in text; the physical world calls for picking the right modality, or several at once, such as picturing where a hand should press on a new appliance. (sp-sergey-levine)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-02 for: "do llms have world models", "llm world model debate", "language models understanding vs pattern matching".

### Asked

- [Ask HN: LeCunian vs. Hintonian schools of thought in AI?](https://news.ycombinator.com/item?id=50685928) (Hacker News, Nov 2026, 1 points)

### Discussed

- [Yann LeCun's $1B Bet Against LLMs (Part 1)](https://www.youtube.com/watch?v=kYkIdXwW2AE) (YouTube, Welch Labs, 1,341,570 views)
- [Richard Sutton – Father of RL thinks LLMs are a dead end](https://www.youtube.com/watch?v=21EYKqUsPfg) (YouTube, Dwarkesh Patel, 813,182 views)
- [Yann LeCun: We Won't Reach AGI By Scaling Up LLMS](https://www.youtube.com/watch?v=4__gg83s_Do) (YouTube, Alex Kantrowitz, 509,179 views)
- [AI Memorized the Internet. That's Not Intelligence. | Yann LeCun](https://www.youtube.com/watch?v=HjKRaty1dU4) (YouTube, Futurology and Berggruen Institute, 189,353 views)
- [Do LLMs Understand? AI Pioneer Yann LeCun Spars with DeepMind’s Adam Brown.](https://www.youtube.com/watch?v=ykfQD1_WPBQ) (YouTube, Pioneer Works, 144,866 views)
- [World Models: Post-LLM AI, explained by Yann LeCun](https://www.youtube.com/watch?v=m7ywFu3Yqh8) (YouTube, À la French, 134,551 views)
- [AI vs Human Thinking: How Large Language Models Really Work](https://www.youtube.com/watch?v=-ovM0daP6bw) (YouTube, IBM Technology, 107,294 views)
- [Can LLMs Understand Meaning?](https://www.youtube.com/watch?v=6iO8TtCs_Cw) (YouTube, Quanta Magazine, 60,223 views)
- and 13 more in `vault/research/q-models-world-models.yaml`

### Answered

- [LLM World Models: When adding a planet destroys the system](https://www.youtube.com/watch?v=Yr0vGBx-2Q8) (YouTube, Dominic Ligot, 16 views)
<!-- catalog:generated:end -->
