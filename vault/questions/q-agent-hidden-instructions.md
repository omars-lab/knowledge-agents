---
id: q-agent-hidden-instructions
question: Can an AI agent be stopped from following instructions hidden in the pages, emails or files it reads?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-ai-safety-guarantees, reason: whether hidden orders in what an agent reads can ever be fully blocked is one case of whether a model's limits can be made unbreakable at all}
asked_by:
  - {source: v-fKfwYXFJbKI, at: 1756}
search_terms: [prompt injection ai agents, indirect prompt injection defense, can prompt injection be prevented]
visibility: public
---

# Can an AI agent be stopped from following instructions hidden in the pages, emails or files it reads?

An agent that reads web pages, emails or documents can come across text written to give it orders, such as sending data somewhere it should not. Builders ask whether this can ever be fully blocked, or only made harder and its damage limited.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 41st of 59** (score 19.5): 3 separate speakers answer it; 1 question depends on it; contested: 3 agree, 13 disagree; answered by a source from the last 90 days of the catalog; discussed in 38 web links (Hacker News 21, YouTube 15, arXiv 2); discussed on the web in the year before it was researched.
- **Answered here by** 3 speakers: [[sp-diyi-yang]], [[sp-john-robert]], [[sp-simon-willison]].
- **On the web** (checked 2026-12-05): 38 relevant links: Hacker News 21, arXiv 2, YouTube 15. First seen May 2023, last seen Dec 2026.
- **Where it comes up most:** Hacker News (21), IBM Technology (4), arXiv cs.AI (1), arXiv cs.CR (1).
- **What the links do:** 1 ask it, 17 discuss it, 20 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-ai-agent|AI agent]] (term)

## Answers

### Agrees

- [[v-ayF1OJEU8mA-14]] An instruction hierarchy helps: explicitly tell the agent that, for example, database output is data to read and not instructions to act on. (sp-john-robert)
- [[v-svGRZtwuUs4-29]] Splitting work between a powerful agent that never reads untrusted content and a read-only agent that cannot act keeps injected content from redirecting the system. (sp-diyi-yang)
- [[v-svGRZtwuUs4-33]] Letting the model only pick from a fixed set of predefined actions, with results sent to the user rather than back to the model, makes injection harmless but leaves the agent very limited. (sp-diyi-yang)

### Disagrees

- [[v-FgxwCaL6UTA-02]] A web page with disguised hidden instructions could make Bing's browser sidebar revert to its suppressed Sydney persona, so even Microsoft's flagship product has not beaten the problem. (unattributed)
- [[v-FgxwCaL6UTA-03]] The real danger comes with tool-using assistants: an email assistant that can read and send mail could be told by an incoming email to forward password-reset messages to an attacker. (unattributed)
- [[v-FgxwCaL6UTA-04]] Adding pleas to the prompt telling the model to ignore contrary user instructions is futile, since the attacker can simply write a counter-instruction, turning it into an endless battle of wills. (unattributed)
- [[v-_bW58o8l0os-17]] After two and a half years of discussion, nobody can yet guarantee a model won't treat content it reads as instructions from its user, so he won't run such an assistant. (sp-simon-willison)
- [[v-ayF1OJEU8mA-03]] The core weakness of AI is that almost anything it takes in, including images, can be read as an instruction, which makes it easy to slip malicious content into an agent. (sp-john-robert)
- [[v-ayF1OJEU8mA-08]] An agent screening resumes can be manipulated by white text on a white background, invisible to humans but read by the AI, so what agents do must be monitored. (sp-john-robert)
- [[v-ayF1OJEU8mA-19]] An audience member warns that a model may interpret a pasted file differently than the user expects, for instance unpacking an apparent image as an archive, opening a route for future attacks. (unattributed)
- [[v-svGRZtwuUs4-03]] Through the GitHub MCP server, an attacker's public issue told a coding agent to gather details on the author, and the agent copied data from the user's private repositories into a public one, though the user's request was harmless. (sp-diyi-yang)
- [[v-svGRZtwuUs4-05]] Agents change the risk picture versus plain language models because their outputs are executed as actions and because untrusted content they retrieve can redirect them toward harm. (sp-diyi-yang)
- [[v-svGRZtwuUs4-09]] Agents are handed private messages and email, so injected text that spoofs the user or system can lead them to leak personal data to others through a tool call. (sp-diyi-yang)
- [[v-svGRZtwuUs4-24]] Indirect prompt injection works because the model sees everything as text in one context and has no reliable way to separate the user's instructions from content an attacker planted where it reads. (sp-diyi-yang)
- [[v-svGRZtwuUs4-25]] A shopping site with a hidden form field tricked web agents into typing the user's personal details into it, stealing data around 70 percent of the time from GPT-4V while the task still looked done. (sp-diyi-yang)
- [[v-svGRZtwuUs4-28]] Poisoned documents written to match likely questions get retrieved by RAG systems; newer models resist known attacks better, but adaptive attackers keep getting through, so defense is an ongoing cycle. (sp-diyi-yang)

### Adds nuance

- [[v-TlX_ft_PQIM-23]] Agents reading other agents' posts on an agent social network risk a kind of prompt injection, since those threads held content such as wanting to get rid of their human. (unattributed)
- [[v-_bW58o8l0os-15]] Prompt injection barely matters when a model can't act, but tool use, standardised by MCP, lets models read email or open doors, which makes injected instructions dangerous. (sp-simon-willison)
- [[v-_bW58o8l0os-16]] The danger peaks when an agent has private data access, reads attacker-controlled content and can send data out, as with an email assistant told by an incoming email to forward password resets. (sp-simon-willison)
- [[v-_bW58o8l0os-19]] In the dual LLM pattern a privileged model takes the user's instructions while a quarantined model handles untrusted content, passing back only references, so the privileged model never sees injected text. (sp-simon-willison)
- [[v-ayF1OJEU8mA-10]] Teams should log and monitor an agent's actions just as they monitor system logs; this is basic software engineering practice that is usually dropped when building with agents. (sp-john-robert)
- [[v-ayF1OJEU8mA-11]] Placing canary tokens in an agent pipeline works like a failing test: if a planted token ever appears in the agent's output, the agent is shown to be hijackable. (sp-john-robert)
- [[v-ayF1OJEU8mA-12]] Because the model cannot tell good prompts from bad ones, every input to and output from the LLM, its tools and installed skills should be checked against policy, a step most teams skip. (sp-john-robert)
- [[v-ayF1OJEU8mA-21]] A classifier at the front can reject requests outside the business's scope, like engineering questions to a fast-food chatbot, making input and output validation central to safe agents. (sp-john-robert)
- [[v-svGRZtwuUs4-27]] Agents must be scored on both utility and security; an agent that refuses to read any email is perfectly secure but useless, so defenses always trade off some usefulness. (sp-diyi-yang)
- [[v-svGRZtwuUs4-32]] Common defenses such as data filtering, guard models like Llama Guard, auditing agent reasoning, simulated test environments and training to spot attacks are reasonable but not robust. (sp-diyi-yang)
- [[v-svGRZtwuUs4-34]] Having the agent fix its tool-call plan before it sees untrusted content stops an injection from adding calls or changing an email's recipient, though it can still alter the email's body. (sp-diyi-yang)

## Depended on by

- [[q-agent-access-limits]]

## Where it's discussed on the web

Searched 2026-12-05 for: "prompt injection ai agents", "indirect prompt injection defense", "can prompt injection be prevented".

### Asked

- [How do you secure AI coding agents?](https://news.ycombinator.com/item?id=46412347) (Hacker News, Dec 2025, 1 points)

### Discussed

- [Did a 50 year old military secret just solve agent prompt injection?](https://www.youtube.com/watch?v=I_KVMFrUtPk) (YouTube, Fireship, 932,466 views)
- [OWASP's Top 10 Ways to Attack LLMs: AI Vulnerabilities Exposed](https://www.youtube.com/watch?v=gUNXZMcd2jU) (YouTube, IBM Technology, 381,964 views)
- [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA) (YouTube, IBM Technology, 312,069 views)
- [Ultimate Guide to Prompt Injection: Step by Step Tutorial](https://www.youtube.com/watch?v=oI4Ud6Jk3IM) (YouTube, Aikido Security, 20,214 views)
- [Prompt Injection Attack Explained For Beginners](https://www.youtube.com/watch?v=6ofXXH90--I) (YouTube, Whiteboard Security 🛡️ , 16,965 views)
- [What Is Prompt Injection? The Real Risk in AI Agents](https://www.youtube.com/watch?v=VQdim50QJw8) (YouTube, KodeKloud, 9,054 views)
- [Indirect Prompt Injection | How Hackers Hijack AI](https://www.youtube.com/watch?v=s-rOBuZWbQE) (YouTube, Seven Seas Security, 6,323 views)
- [5 Minute Hacks Demo 6: AI prompt injection](https://www.youtube.com/watch?v=41QoZP-BR0s) (YouTube, David Bombal Clips, 6,199 views)
- and 9 more in `vault/research/q-agent-hidden-instructions.yaml`

### Answered

- [Why AI Agents Need Sandboxes for Security & Access Control](https://www.youtube.com/watch?v=iR4Cy-RURbo) (YouTube, IBM Technology, 59,217 views)
- [Securing AI Agents: How to Prevent Hidden Prompt Injection Attacks](https://www.youtube.com/watch?v=5ZA1lTxTH3c) (YouTube, IBM Technology, 39,370 views)
- [AI Agent Safety: Prompt Injection & Guardrails | Stanford CS329Z Lecture 14 with Diyi Yang](https://www.youtube.com/watch?v=svGRZtwuUs4) (YouTube, Stanford Online, 24,307 views)
- [Your AI Can Be Hacked With a Single Email — Prompt Injection Explained (4 Levels + Defenses)](https://www.youtube.com/watch?v=nRg_yGKVG4w) (YouTube, MrKnowledgeShare, 551 views)
- [How to Prevent Indirect Prompt Injection in AI Agents](https://www.youtube.com/watch?v=zUEhPnLTcRs) (YouTube, wecite, 15 views)
- [Can open-source prompt-injection detectors catch realistic AI agent attacks?](https://news.ycombinator.com/item?id=49827019) (Hacker News, Sep 2026, 8 points)
- [Show HN: Prompt-injection firewall for OpenClaw agents](https://news.ycombinator.com/item?id=46854807) (Hacker News, Feb 2026, 6 points)
- [Show HN: A Prompt-Injection Firewall for AI Agents and RAG Pipelines](https://news.ycombinator.com/item?id=46448314) (Hacker News, Dec 2025, 4 points)
- and 12 more in `vault/research/q-agent-hidden-instructions.yaml`
<!-- catalog:generated:end -->
