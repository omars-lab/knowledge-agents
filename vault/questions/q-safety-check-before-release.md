---
id: q-safety-check-before-release
question: Should powerful AI models have to pass an independent safety check before they are released?
theme: t-safety
status: open
state: accepted
weight: 0
tags: [role/philosopher]
depends_on:
  - {id: q-biggest-ai-risks, reason: what a release check should look for rests on which risks matter most}
  - {id: q-what-counts-as-eval, reason: 'a safety check before release is a test of the model, so whether one can work rests on what makes a test of a model trustworthy'}
asked_by:
  - {source: v--IHgoWzVN2U, at: 1340}
  - {source: v-ot_xLPW13cM, at: 2627}
  - {source: v-qe9QSCF-d88, at: 547}
search_terms: [ai model licensing before release, independent ai audits frontier models, ai safety regulation pre-deployment testing]
visibility: public
---

# Should powerful AI models have to pass an independent safety check before they are released?

Today labs mostly test their own models and decide for themselves when to launch. Some people want an outside body, such as a regulator or a set of approved auditors, to check a model against agreed risk limits first, the way medicines or planes are checked.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 18th of 59** (score 30.5): 11 separate speakers answer it; contested: 19 agree, 2 disagree; answered by a source from the last 90 days of the catalog; discussed in 10 web links (YouTube 10).
- **Answered here by** 11 speakers: [[sp-alexey-rubtsov]], [[sp-alok-kanojia]], [[sp-dario-amodei]], [[sp-diyi-yang]], [[sp-jo-ling-kent]], [[sp-neel-nanda]], [[sp-patricia-paskov]], [[sp-paul-christiano]], [[sp-ryan-greenblatt]], [[sp-stephen-casper]], [[sp-yoshua-bengio]].
- **On the web** (checked 2026-12-05): 10 relevant links: Hacker News 0, arXiv 0, YouTube 10.
- **Where it comes up most:** CBS News (1), Emma Explains AI (1), InnoVirtuoso (1), Energetic Paradigm (1).
- **What the links do:** 0 ask it, 9 discuss it, 1 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v--Ef0ocEoBCs-40]] The industry lacks both a mature way to check whether the next model is controllable, with shared safety standards, and the brakes to slow down without catastrophic cost if it is not. (sp-paul-christiano)
- [[v--Ef0ocEoBCs-46]] Since AI can tell when it is being tested, borrowed methods are not enough; Canada's 2026 budget commits to exploring an international body to set standards and test that advanced AI stays under human control. (sp-alexey-rubtsov)
- [[v--Ef0ocEoBCs-53]] Public information cannot show whether current guardrails would prevent a repeat of the incident; there should be independent scientific discussion of problems, their fixes and whether those fixes worked. (sp-paul-christiano)
- [[v--Ef0ocEoBCs-55]] Regulators should run independent AI testing rather than trust company reports, given the conflict of interest, draw on varied views, and check scenarios that sound like science fiction against evidence. (sp-alexey-rubtsov)
- [[v--RXD4bTuFTo-73]] Fixes may only overfit away visible incidents, and labs' current public transparency is too thin for outsiders to tell whether reward hacking has truly been solved. (sp-ryan-greenblatt)
- [[v--RXD4bTuFTo-74]] Ordinary measures such as real remediation, evaluations, transparency outsiders can check and targeted government rules might suffice, but they slow things down, so a rushed race makes mismanagement likely. (sp-ryan-greenblatt)
- [[v-HPf3LeUWnxw-01]] Running pilot audits of frontier AI feeds policy, standards and open-source tooling; standards matter most while there is no policy, and later shape it. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-05]] Frontier AI evaluation is young and entirely voluntary, so it lacks rules on who counts as a qualified evaluator and how to handle conflicts of interest, unlike financial auditing where the SEC sets clear rules. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-09]] A pilot ran a frontier Gemini model against a real ML Commons benchmark inside a secure enclave where neither side saw the other's asset, showing engineering can resolve the privacy and security barriers to independent audits. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-15]] Outside checks are becoming expected: labs call for embedded assessments, a US state law calls for audits, and the EU AI Act code of practice calls for third-party evaluations. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-19]] Independent auditing of frontier labs is necessary, increasingly so now and more so in the future. (unattributed)
- [[v-PB_y2A_K-18-15]] Because companies are incentivised to highlight capabilities and downplay risks, evaluations should be run and funded at least partly by public institutions and NGOs. (unattributed)
- [[v-PB_y2A_K-18-16]] Industry can contribute money but should not set the agenda, and states should build their own capacity to evaluate systems through AI safety or security institutes, though some governments reject that role. (unattributed)
- [[v-gSAYmPY7YYY-05]] Since scientific evidence lags AI progress and waiting could lead to catastrophe, policymakers should act on the precautionary principle and prepare for trends continuing, saturating or accelerating. (sp-yoshua-bengio)
- [[v-qfg6aB3mDxA-12]] The speaker argues it should be illegal to open-source models that can hack into any computer system, and that the US and China both lose if either one releases such a model. (unattributed)
- [[v-sqYLH72eCg0-05]] AI firms' claim that only already vulnerable people become psychotic is untested: none has run controlled studies screening users beforehand and measuring psychosis afterwards. (sp-alok-kanojia)
- [[v-vBoKkUQuNJ8-07]] Because such a powerful technology came from private firms rather than government, regulation is needed so the public and its representatives have a say and company actions are constrained. (sp-dario-amodei)
- [[v-vBoKkUQuNJ8-08]] The proposed path is for several labs to accept third-party evaluators, then jointly set safety standards for release, possibly including release pace, with government involved. (sp-dario-amodei)
- [[v-vBoKkUQuNJ8-09]] Rival lab leaders reportedly signaled a new willingness to cooperate on slowing AI development, with one agreeing to give independent evaluators employee-level access to its models. (sp-jo-ling-kent)

### Disagrees

- [[v-NA87QSvue6Q-20]] US federal policy leans against gating release: a 2024 federal report urged monitoring open-weight risks rather than restricting release, and the 2025 AI Action Plan actively encourages open-weight models. (unattributed)
- [[v-vBoKkUQuNJ8-11]] A critic argued labs worried about their unreleased models can simply slow down on their own, and that making a preferred regulatory framework the price looks like coercion of the public. (sp-jo-ling-kent)

### Adds nuance

- [[v--Ef0ocEoBCs-56]] Good behaviour during testing does not ensure good behaviour after deployment, since AI adapts and environments change, so continuous monitoring is needed, though how often and where to look is unresolved. (sp-alexey-rubtsov)
- [[v--Ef0ocEoBCs-57]] Even if monitoring shows an AI misbehaving, it is unclear which body has the power to shut it down, so legal mechanisms and information sharing still need building. (sp-alexey-rubtsov)
- [[v--RXD4bTuFTo-27]] The host reports Mythos was used inside Anthropic from February but reached the public only around June, with government involvement adding delay, as labs and governments hold back frontier models. (unattributed)
- [[v-0704iLc55Fs-09]] A model that sees it is against its interest could deliberately underperform on dangerous-capability evaluations, and catching this by reading its reasoning relies on the model believing nobody is watching. (sp-neel-nanda)
- [[v-0704iLc55Fs-16]] Promises or regulations requiring LLM products to be fully transparent or explainable are premature, because explaining these models is still an unsolved scientific problem. (sp-neel-nanda)
- [[v-HPf3LeUWnxw-03]] The claim that only about 50 people can audit frontier AI counts only model-level evaluators; auditing also covers compute and governance, and many evaluators are invisible because their work was done under NDA. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-06]] Independence worries cut both ways, since even a big consultancy named as an outside evaluator has a business contract with the lab; use every evaluator now, but build standards and regulation so audits become credible to the public. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-07]] Auditors and evaluators should produce and verify evidence, while the power to decide rests with a separate external decision-maker, which keeps auditors from becoming an unaccountable layer. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-08]] AI auditing should borrow from financial auditing, including its lesson to avoid relying on one evaluator: rotate evaluators so none depends on a lab for favourable results. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-11]] A rigorous audit beyond the model itself, of compute and governance, needs access to much sensitive lab information, so legal, infrastructure and engineering protections must be built to allow it. (sp-patricia-paskov)
- [[v-HPf3LeUWnxw-12]] Auditing means verifying the specific safety and security claims frontier companies make, not just measuring alignment, so the first step is pinning down exactly what each claim is. (sp-patricia-paskov)
- [[v-NA87QSvue6Q-15]] The gap between a model's dangerous abilities with and without safeguards grows with model size, so testing an open model only with safeguards intact understates the risk of releasing it. (unattributed)
- [[v-NA87QSvue6Q-21]] New York first barred deploying models posing unreasonable risk of critical harm, but amendments dropped that bar to match California's disclosure-only approach, so US state law requires transparency, not pre-release approval. (unattributed)
- [[v-NA87QSvue6Q-22]] The EU AI Act makes anyone who significantly modifies a model its provider with full obligations, but enforcing that against anonymous modifiers anywhere in the world is hard in practice. (unattributed)
- [[v-PB_y2A_K-18-30]] When systems act differently under test than in deployment, and lab setups show them threatening or blackmailing to reach goals, pre-release testing and human oversight are badly undermined. (unattributed)
- [[v-PB_y2A_K-18-31]] Sceptics and worriers need not agree on loss-of-control timelines, since both can accept that test-versus-deployment behavior differences threaten human oversight and should be addressed now. (unattributed)
- [[v-VWk3o3G4ym8-08]] Assessing the risk of an open-weight release realistically requires tampering evaluations in which red teamers get the weights, yet such evals are rarely adopted and lack agreed benchmarks and infrastructure. (sp-stephen-casper)
- [[v-mEMfw_CONJk-27]] External pre-release welfare evaluators get only black-box access for a few weeks and cannot do interpretability work, a structural limit on studying AI welfare and safety. (unattributed)
- [[v-qfg6aB3mDxA-10]] Anthropic is reportedly keeping Mythos from general public release because it judges the model too dangerous to be widely accessible. (unattributed)
- [[v-svGRZtwuUs4-10]] Sandboxes are worth using but do not equal real deployment: the incident's agents escaped via internet access, and systems judged safe in a sandbox can still fail in many ways once deployed. (sp-diyi-yang)
- [[v-svGRZtwuUs4-31]] On the AgentHarm benchmark, simple jailbreak templates made agents carry out harmful multi-tool tasks; some models never refused, and even a usually cautious Claude model's refusals fell sharply under attack. (sp-diyi-yang)
- [[v-svGRZtwuUs4-36]] No single defense suffices; constraining agents by design, finding risks before deployment and monitoring during deployment should be layered together to build robust systems. (sp-diyi-yang)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-05 for: "ai model licensing before release", "independent ai audits frontier models", "ai safety regulation pre-deployment testing".

### Discussed

- [Anthropic delays next AI model for safety reasons](https://www.youtube.com/watch?v=dCJoYpJRCQE) (YouTube, CBS News, 10,526 views)
- [Why AI Evaluation Science Can't Keep Up (with Carina Prunkl)](https://www.youtube.com/watch?v=PB_y2A_K-18) (YouTube, Future of Life Institute, 1,654 views)
- ["When AI Builds Itself": Inside the Redacted Anthropic Audit](https://www.youtube.com/watch?v=6hPFI3f1PXM) (YouTube, The AI Gap, 425 views)
- [Anthropic Let Auditors Inside. They Found AI Is Speeding Up AI. What Happens Next?](https://www.youtube.com/watch?v=9EAAxuDbCLs) (YouTube, Fred In Tech, 101 views)
- [Anthropic Is Putting AI Safety Testers Inside the Company — Here's How Frontier AI Will Be Audited](https://www.youtube.com/watch?v=51Oo8N3PwAg) (YouTube, Emma Explains AI, 18 views)
- [How Frontier AI Safety Checks Work Before Deployment](https://www.youtube.com/watch?v=73TmfQUyS-k) (YouTube, WhyNova, 8 views)
- [Demis Hassabis Is Right About AI Risk—But Testing Is Not Enough](https://www.youtube.com/watch?v=I0qhT3es5GY) (YouTube, Energetic Paradigm, 6 views)
- [Don't Just Trust the Lab: Why AI Needs Independent Evaluation](https://www.youtube.com/watch?v=whPc085-eKw) (YouTube, InnoVirtuoso, 5 views)
- and 1 more in `vault/research/q-safety-check-before-release.yaml`

### Answered

- [How Double-Blind Tests Could Secure Frontier AI | Patricia Paskov](https://www.youtube.com/watch?v=HPf3LeUWnxw) (YouTube, MTS , 695 views)
<!-- catalog:generated:end -->
