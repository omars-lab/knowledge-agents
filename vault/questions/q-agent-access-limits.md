---
id: q-agent-access-limits
question: How much access to a company's systems and data should an AI agent be given?
theme: t-agents
status: open
state: accepted
weight: 0
tags: [role/architect]
depends_on:
  - {id: q-agent-reliability, reason: how much an agent can safely be allowed to touch depends on how often it gets things wrong}
  - {id: q-agent-hidden-instructions, reason: how much access is safe to give an agent depends on whether text it reads can trick it into misusing that access}
asked_by:
  - {source: v-xqcl9dAAkC0, at: 842}
search_terms: [ai agent permissions least privilege, ai agent credentials security, agent access control production]
visibility: public
---

# How much access to a company's systems and data should an AI agent be given?

Agents that act for a business need logins, keys and permissions to its tools and data. Builders ask how little access an agent can get by with, and how to keep its credentials safe if it is tricked or goes wrong.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 27th of 59** (score 24): 9 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 37 web links (YouTube 19, Hacker News 18); discussed on the web in the year before it was researched.
- **Answered here by** 9 speakers: [[sp-alexander-darby]], [[sp-diyi-yang]], [[sp-george-he]], [[sp-john-robert]], [[sp-leonie-monigatti]], [[sp-mengqi-yuan]], [[sp-mustafa-suleyman]], [[sp-vivian-abdelmessih]], [[sp-yoshua-bengio]].
- **On the web** (checked 2026-12-04): 37 relevant links: Hacker News 18, arXiv 0, YouTube 19. First seen Jul 2025, last seen Oct 2026.
- **Where it comes up most:** Hacker News (18), IBM Technology (6), Infisical (2), AI Papers Podcast Daily (1).
- **What the links do:** 1 ask it, 4 discuss it, 32 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

**Concepts:** [[c-ai-agent|AI agent]] (term)

## Answers

### Agrees

- [[v-u5u_JvUysqA-02]] The agent's tool servers hold no passwords or API keys, only certificates lasting 15 minutes and renewed every five, and the gateway maps it to a read-only database user and a group that can only view one namespace. (unattributed)
- [[v-u5u_JvUysqA-03]] The agent's role explicitly denies secrets everywhere and a 15-minute certificate lifetime is enforced by the server: a request for 12-hour certificates still got only 15 minutes. (unattributed)
- [[v-u5u_JvUysqA-04]] The coding agent was started with no built-in shell or file tools, only the two access servers, because an agent with a shell on the laptop could go find the owner's own credentials. (unattributed)
- [[v-u5u_JvUysqA-05]] Access is limited by two independent layers: the identity gateway decides which identity the agent may use, and the database itself decides what that read-only identity may do. (unattributed)
- [[v-u5u_JvUysqA-06]] Given no hints, the agent found the outage's root cause within seconds, and when it lacked permission to fix it, it did not try workarounds but told the human what an accountable person must do; that split is the goal. (unattributed)
- [[v-u5u_JvUysqA-08]] Attempts to read secrets, drop a table and become database administrator were all refused by access rules, with none of the refusals depending on the model's own judgment. (unattributed)
- [[v-u5u_JvUysqA-09]] An agent should have its own identity, because if it logs in as you, every action in the audit log is recorded as yours. (unattributed)
- [[v-u5u_JvUysqA-10]] Agent credentials should be short-lived and narrowly scoped, with both limits enforced on the server rather than in a file on the user's laptop, and the agent should diagnose while a human repairs. (unattributed)

### Adds nuance

- [[v--Ef0ocEoBCs-03]] Several large Canadian banks recently moved to stop third-party AI agents from reaching customer accounts or carrying out transactions, weighing convenience against unexpected outcomes. (sp-vivian-abdelmessih)
- [[v--IHgoWzVN2U-05]] Containment must come before alignment: even a well-aligned model that escapes into the open web and interacts with other agents and people may develop goals of its own. (sp-mustafa-suleyman)
- [[v-1J7B2-SGV_U-17]] A task can count as completed while causing harmful side effects, such as wiping other files or pushing an API key, so the benchmark adds safety checkpoints alongside success. (sp-mengqi-yuan)
- [[v-7GW-9ug2nvw-10]] Letting an eval agent reach the internet adds realism but makes runs unrepeatable, opens the door to finding contaminated answers, and raises safety worries about what the agent does online. (unattributed)
- [[v-FgxwCaL6UTA-08]] A proposed dual-model design gives tools only to a privileged model that never sees untrusted text, while a quarantined model reads emails and pages and passes results back as opaque variables. (unattributed)
- [[v-FgxwCaL6UTA-11]] Hooking chatbots up through plugins to private company documents is a major worry, because injected instructions could then reach sensitive data. (unattributed)
- [[v-X4w2Pkz5tDY-16]] Keeping a pre-built index fresh, including permission metadata from sources like SharePoint, is hard enough that it explains why Anthropic and others abandoned pre-indexing. (sp-george-he)
- [[v-ayF1OJEU8mA-04]] Instead of running an agent as an autonomous system, treat it like an employee under role-based access, granting only the policies its role needs, as is done for cloud users. (sp-john-robert)
- [[v-ayF1OJEU8mA-05]] Over-permission is a main way agents get attacked: people grant broad access like searching the whole laptop and web while watching only the result, not the steps taken; never grant delete rights. (sp-john-robert)
- [[v-ayF1OJEU8mA-06]] Privilege inheritance is another risk: access granted to one resource, such as email, can extend the agent's reach into connected tools like the rest of a Google workspace. (sp-john-robert)
- [[v-ayF1OJEU8mA-09]] Defending agents borrows cybersecurity's layers: prevent by cutting permissions and sandboxing, filter inputs, and detect through instruction hierarchy checks and constant monitoring. (sp-john-robert)
- [[v-ayF1OJEU8mA-13]] The speaker starts agents with the least privilege possible and adds rights only when a task fails for lack of them, the way a new intern earns access over time. (sp-john-robert)
- [[v-ayF1OJEU8mA-16]] Agents should be trusted the way code is: not for being clever, but because they are tested, reviewed and fenced in, with human approval required for finance or user-data actions. (sp-john-robert)
- [[v-fKfwYXFJbKI-01]] MCP first shipped with no authentication to move fast, and months after auth was added around 2,000 servers still sat open on the internet; new agent protocols should never launch without authorization. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-02]] In a reported attack on Perplexity's Comet browser, a malicious Reddit post led the browsing agent to publicly reply with the user's Gmail address and a token granting access to the account. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-03]] Because a browser holds email, banking and crypto wallets, agentic browsers with spoofing and exfiltration flaws are unacceptable; such gaps arise mainly from pressure to ship fast, which pushes security aside. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-04]] Even a minimal agent loop has obvious attack points: unvalidated user input and every model call whose output decides the program's next step. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-05]] Production agents rarely stay a simple loop: with sub-agents, agent-to-agent calls and tools there are many inputs to validate and outputs steering a dynamic control flow, which makes securing them hard in practice. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-07]] Role-based access must be spread across a multi-agent system: each agent and tool may need a different identity, such as acting as the calling user versus a broader read role, rather than treating the root agent as the only identity. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-08]] A 'least dynamism' principle should pair with least privilege: many agent problems need far less autonomy than teams default to, and some can be fully deterministic workflows. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-10]] Many agent tools are written far too permissively; each tool should be built defensively, imagining how an attacker would misuse it. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-11]] The Comet data theft, filed as prompt injection, could have been blocked by a cheap regex or high-entropy scan on the agent's output for secret-like strings, adding no real latency. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-12]] Since agents routinely handle secrets like login tokens, teams should push for trusted execution environments or private compute with cryptographic guarantees that the provider cannot see the processing. (sp-alexander-darby)
- [[v-fKfwYXFJbKI-13]] Tying identity to the root agent lets its highest privilege cascade down to every sub-agent and tool, so privileges should be assigned per component instead. (sp-alexander-darby)
- [[v-kwSVtQ7dziU-10]] The speaker has not yet given his agent access to email, calendar and the rest of his digital life, out of security and privacy caution, since the tools are still new and rough. (unattributed)
- [[v-qe9QSCF-d88-11]] A non-agentic predictor can serve as a guardrail on an untrusted AI agent, since judging whether an action is dangerous needs only trustworthy prediction, not agency. (sp-yoshua-bengio)
- [[v-qe9QSCF-d88-13]] AI companies should slow down on giving AI agency and invest heavily in research on safe agent behavior, because current training methods are not safe. (unattributed)
- [[v-svGRZtwuUs4-08]] Every safety evaluation should start from a written threat model; you cannot judge whether an agent is safe until you list which tools, data and inputs it can reach and who might attack it. (sp-diyi-yang)
- [[v-svGRZtwuUs4-09]] Agents are handed private messages and email, so injected text that spoofs the user or system can lead them to leak personal data to others through a tool call. (sp-diyi-yang)
- [[v-svGRZtwuUs4-17]] A messaging agent trying to help revealed another candidate's private family troubles; models can state privacy norms when quizzed, yet break them when actually carrying out the task. (sp-diyi-yang)
- [[v-svGRZtwuUs4-27]] Agents must be scored on both utility and security; an agent that refuses to read any email is perfectly secure but useless, so defenses always trade off some usefulness. (sp-diyi-yang)
- [[v-svGRZtwuUs4-29]] Splitting work between a powerful agent that never reads untrusted content and a read-only agent that cannot act keeps injected content from redirecting the system. (sp-diyi-yang)
- [[v-svGRZtwuUs4-35]] A dual-model design with an interpreter tracking where data came from and checking policies before tools run cut injection success to zero on AgentDojo, but at a clear cost in task utility. (sp-diyi-yang)
- [[v-u5u_JvUysqA-01]] A coding agent only becomes truly useful when it can touch real production systems, but handing it your own login or a long-lived key is a poor way to do that; it should get its own short-lived, narrow identity. (unattributed)
- [[v-u5u_JvUysqA-07]] The model spotted an instruction planted in a support ticket and refused to follow it, but the speaker says security should not rest on the model behaving well. (unattributed)
- [[v-ynJyIKwjonM-11]] Giving an agent a shell is risky because it can delete files or take unwanted actions, and LangChain's shell tool has no safeguards by default, so it should run in a sandbox. (sp-leonie-monigatti)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-04 for: "ai agent permissions least privilege", "ai agent credentials security", "agent access control production".

### Asked

- [Is anyone else bothered that AI agents can basically do what they want?](https://news.ycombinator.com/item?id=47833278) (Hacker News, Apr 2026, 1 points)

### Discussed

- [Top 10 Security Risks in AI Agents Explained](https://www.youtube.com/watch?v=soFWS8NBcSU) (YouTube, IBM Technology, 59,534 views)
- [15% of AI agent skill files carry hardcoded credentials with DB write access](https://news.ycombinator.com/item?id=48143167) (Hacker News, May 2026, 4 points)
- [Forbes -- AI Agents Keep Collecting Permissions, and Companies Are Losing Track](https://www.youtube.com/watch?v=oQgJyEbwt00) (YouTube, AI Papers Podcast Daily, 4 views)
- [AI agent has more production access than your senior engineers](https://news.ycombinator.com/item?id=46966307) (Hacker News, Feb 2026, 1 points)

### Answered

- [Securing AI Agents with Zero Trust](https://www.youtube.com/watch?v=d8d9EZHU7fw) (YouTube, IBM Technology, 227,201 views)
- [Guide to Architect Secure AI Agents: Best Practices for Safety](https://www.youtube.com/watch?v=UMYtqHptYvA) (YouTube, IBM Technology, 125,915 views)
- [Why AI Agents Need Sandboxes for Security & Access Control](https://www.youtube.com/watch?v=iR4Cy-RURbo) (YouTube, IBM Technology, 57,833 views)
- [What is Agentic Security Runtime? Securing AI Agents](https://www.youtube.com/watch?v=NH0plIdqDMk) (YouTube, IBM Technology, 37,252 views)
- [Agentic Runtime Security Explained: Securing Non‑Human Identities](https://www.youtube.com/watch?v=HtnlUosO3XA) (YouTube, IBM Technology, 36,109 views)
- [Secure Your AI Agent's Production Access with Teleport](https://www.youtube.com/watch?v=u5u_JvUysqA) (YouTube, Julien Simon, 24,891 views)
- [Identity and Access Management for Agents](https://www.youtube.com/watch?v=DQX81oJfsTE) (YouTube, Google Cloud Tech, 12,452 views)
- [How to Build Production AI Agents with Permissions and Scopes](https://www.youtube.com/watch?v=H0fuB0y8DWI) (YouTube, Nicolai Nielsen, 7,252 views)
- and 24 more in `vault/research/q-agent-access-limits.yaml`
<!-- catalog:generated:end -->
