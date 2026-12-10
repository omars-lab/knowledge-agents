---
id: q-reasoning-models
question: What changes when a model thinks longer before it answers?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-scaling-continues, reason: thinking longer is one answer to where gains come from now}
asked_by: []
search_terms: [reasoning models, test time compute, chain of thought reasoning llm]
visibility: public
---

# What changes when a model thinks longer before it answers?

Spending more compute at answer time helps on some tasks and not others. Which, and at what cost?

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 38th of 59** (score 21): 6 separate speakers answer it; 2 questions depend on it; answered by a source from the last 90 days of the catalog; discussed in 53 web links (Hacker News 21, YouTube 20, arXiv 12); discussed on the web in the year before it was researched.
- **Answered here by** 6 speakers: [[sp-gary-marcus]], [[sp-maya-murad]], [[sp-nathan-lambert]], [[sp-nikita-namjoshi]], [[sp-sergey-levine]], [[sp-yann-lecun]].
- **On the web** (checked 2026-11-28): 53 relevant links: Hacker News 21, arXiv 12, YouTube 20. First seen Oct 2024, last seen Nov 2026.
- **Where it comes up most:** Hacker News (21), arXiv cs.AI (5), arXiv cs.LG (3), arXiv cs.CL (2).
- **What the links do:** 0 ask it, 6 discuss it, 47 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-test-time-compute|thinks longer]] (method)

## Answers

### Agrees

- [[v-21EYKqUsPfg-09]] The interviewer counters that in chain-of-thought a model will notice its approach to a math problem is wrong and restart with another, so some flexible self-correction exists within context. (unattributed)
- [[v-F8NKVhkZZWI-03]] Letting a language model plan and break a hard problem into parts, adjusting the plan when stuck, gives better odds of success than taking its first quick answer. (sp-maya-murad)
- [[v-aI7XknJJC5Q-14]] Reasoning models make several passes instead of one fixed-time pass, spending longer on harder problems, apparently by imitating people talking through steps, though nobody has made this work well everywhere. (unattributed)
- [[v-fGKNUvivvnc-17]] A model can sometimes notice after giving an answer that it may be wrong, but it needs to write the answer out first to reflect on it. (unattributed)
- [[v-jQcsVk0KWiQ-02]] Reasoning models like o1 broke a plateau in how long a task models can complete, but continuing that trend takes deliberate human effort on new capabilities; progress is not automatic. (sp-nathan-lambert)
- [[v-lTSetFVnFcE-21]] The reasoning paradigm is driving substantial progress on the hardest closed-ended exam, and scores are expected to rise quickly without meaning the test is easy. (unattributed)
- [[v-loXZk5uYWLE-06]] Reasoning in token space gives a model a sense of steps unfolding in time, so it can compose operations instead of acting statelessly, and that makes it much more capable. (unattributed)
- [[v-qLgGYhZJkVs-03]] Test-time compute, letting a model generate more tokens to think harder, is a powerful way to give robot models the grounding and problem-solving that whole-job requests need. (sp-sergey-levine)
- [[v-xCRvOUykOX0-01]] Thinking or reasoning models spend more tokens while producing an answer, and this lets them do better on hard tasks such as coding, advanced math and data analysis. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-03]] Training scale is only half the story; researchers began asking whether spending more compute at answer time, called test-time compute, could also make models better. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-04]] Prompting a model to write out intermediate steps before its final answer, as in the original chain-of-thought work, makes a correct answer more likely on reasoning problems. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-05]] Chain of thought helps because each token comes from one forward pass; answering at once forces the whole problem into a single pass, while writing steps spreads the work over many passes. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-07]] A stronger way to use extra samples is to have a separate verifier or reward model score each candidate answer and return the best-scoring one rather than the most frequent. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-08]] Ranking many sampled answers does not explain very long reasoning traces; those come from reinforcement learning in post-training that teaches the model to produce long chains of thought. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-09]] Supervised fine-tuning on worked solutions can teach reasoning, but reinforcement learning is what truly unlocked the jump in model thinking and reasoning ability. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-10]] Reasoning is trained by having the model attempt problems with objectively checkable answers, such as math or logic, where a verifiable reward gives clear, unambiguous feedback. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-11]] During reinforcement learning the model's reasoning chains grow longer on their own, without extra labeled data, and the longer chains tend to go with better performance. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-13]] Earlier scaling laws imply that letting a model think longer, meaning more compute at answer time, should improve its correctness on complex tasks. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-14]] Thinking models differ in design and the field is still early, but they share one core idea: getting the model to use answer-time compute more effectively. (sp-nikita-namjoshi)

### Adds nuance

- [[v-0dRouBLcvMs-07]] Even when explicitly allowed to say it didn't know, chatbots guessed several different wrong birthdays; only a thinking mode that searched for over a minute finally admitted it did not know. (unattributed)
- [[v-72Xj8k5WQX4-11]] A stronger design than fixed forward passes searches at inference time for an action sequence whose outcome, predicted by an internal world model, best meets a task objective; it needs a world model. (sp-yann-lecun)
- [[v-aI7XknJJC5Q-02]] In Kahneman's terms, neural networks resemble fast, reflexive System 1 thinking and have never been good at slow, deliberate System 2 reasoning, and they still are not. (sp-gary-marcus)
- [[v-cb-5al2__wA-11]] The team's agent scaffold pushes the model to double-check and keep working rather than exit early, which improves verification but can also make it loop on an answer that was already right. (unattributed)
- [[v-cb-5al2__wA-19]] Their agent runs several independent attempts and takes a majority vote on the answer, with diversity coming only from sampling temperature and no smart merging of the runs. (unattributed)
- [[v-fGKNUvivvnc-08]] The visible reasoning a model writes out is thinking out loud, not its real internal process, so calling it the model's thought process is misleading. (unattributed)
- [[v-jQcsVk0KWiQ-06]] Reasoning models overthink: they spend hundreds to a thousand tokens on trivial sums and 10 to 100 times more tokens than instruction models, which wastes infrastructure, money and user waiting time. (sp-nathan-lambert)
- [[v-jQcsVk0KWiQ-07]] Reasoning models like the latest DeepSeek R1 dive straight into a problem without sketching a plan, so tens of thousands of tokens can go the wrong way; products prompt them to plan, but planning should become native. (sp-nathan-lambert)
- [[v-xCRvOUykOX0-06]] Sampling many answers and returning the most common one buys accuracy only sometimes; on subtle tasks the gains plateau because the same reasoning mistakes recur across samples. (sp-nikita-namjoshi)
- [[v-xCRvOUykOX0-12]] In practice both are combined: supervised fine-tuning bootstraps consistent formats and instruction following, while reinforcement learning makes reasoning generalize to new, unseen variants of a task. (sp-nikita-namjoshi)

## Depended on by

- [[q-rl-vs-fine-tuning-reasoning]]
- [[q-see-inside-models]]

## Where it's discussed on the web

Searched 2026-11-28 for: "reasoning models", "test time compute", "chain of thought reasoning llm".

### Discussed

- [Chain-of-thought explained | Aravind Srinivas and Lex Fridman](https://www.youtube.com/watch?v=w9eQJdBRC5o) (YouTube, Lex Clips, 41,905 views)
- [Understanding the Structure of Reasoning in Language Models](https://www.youtube.com/watch?v=gAwCSHujtGo) (YouTube, Simons Institute for the Theory of Computing, 39,638 views)
- [Is Chain-of-Thought Reasoning of LLMs a Mirage? A Data Distribution Lens](https://news.ycombinator.com/item?id=44872850) (Hacker News, Aug 2025, 160 points)
- [OpenAI's new reasoning AI models hallucinate more](https://news.ycombinator.com/item?id=43732506) (Hacker News, Apr 2025, 123 points)
- [Compound AI, test-time compute, and wasting your users' time](https://news.ycombinator.com/item?id=42009981) (Hacker News, Oct 2024, 5 points)
- [Implications of Large-Scale Test-Time Compute](https://news.ycombinator.com/item?id=50227852) (Hacker News, Oct 2026, 2 points)

### Answered

- [What Are Large Reasoning Models (LRMs)? Smarter AI Beyond LLMs](https://www.youtube.com/watch?v=enLbj0igyx4) (YouTube, IBM Technology, 169,434 views)
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models (Full Paper Review)](https://www.youtube.com/watch?v=ut5kp56wW_4) (YouTube, Yannic Kilcher, 128,500 views)
- [Stanford CME295 Transformers & LLMs | Autumn 2025 | Lecture 6 - LLM Reasoning](https://www.youtube.com/watch?v=k5Fh-UgTuCo) (YouTube, Stanford Online, 107,830 views)
- [Stanford CS25: V5 I Large Language Model Reasoning, Denny Zhou of Google Deepmind](https://www.youtube.com/watch?v=ebnX5Ur1hBk) (YouTube, Stanford Online, 91,760 views)
- [How do thinking and reasoning models work?](https://www.youtube.com/watch?v=xCRvOUykOX0) (YouTube, Google for Developers, 56,741 views)
- [OpenAI o1's New Paradigm: Test-Time Compute Explained](https://www.youtube.com/watch?v=pi7LF-OpO6k) (YouTube, bycloud, 51,921 views)
- [Understanding and Effectively Using AI Reasoning Models](https://www.youtube.com/watch?v=f0RbwrBcFmc) (YouTube, LangChain, 50,074 views)
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters (Paper)](https://www.youtube.com/watch?v=AfAmwIP2ntY) (YouTube, Yannic Kilcher, 31,819 views)
- and 39 more in `vault/research/q-reasoning-models.yaml`
<!-- catalog:generated:end -->
