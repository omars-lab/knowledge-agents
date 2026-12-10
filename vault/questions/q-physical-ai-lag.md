---
id: q-physical-ai-lag
question: How far will robots and other physical AI lag behind AI that works on screens?
theme: t-capabilities
status: open
state: accepted
weight: 0
tags: [role/philosopher]
depends_on: []
asked_by:
  - {source: v-4e3Gd7CruCU, at: 805}
  - {source: v-kwSVtQ7dziU, at: 3266}
search_terms: [physical ai vs digital ai, robotics foundation models progress, when will general purpose robots arrive]
visibility: public
---

# How far will robots and other physical AI lag behind AI that works on screens?

AI that writes and codes has moved fast, while robots outside tidy factories still struggle with odd situations, hardware costs and energy. People ask how big that gap is and when robots will matter at economic scale.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## At a glance

- **Rank 54th of 59** (score 13.3): 4 separate speakers answer it; answered by a source from the last 90 days of the catalog; discussed in 9 web links (YouTube 8, Hacker News 1); discussed on the web in the year before it was researched.
- **Answered here by** 4 speakers: [[sp-anton-korinek]], [[sp-chelsea-finn]], [[sp-joel-becker]], [[sp-ken-goldberg]].
- **On the web** (checked 2026-12-05): 9 relevant links: Hacker News 1, arXiv 0, YouTube 8. First seen Mar 2026, last seen Mar 2026.
- **Where it comes up most:** Hacker News (1), Microsoft Cloud (1), Albert Tan (1), Y Combinator (1).
- **What the links do:** 1 ask it, 8 discuss it, 0 answer it.
- **Not searched:** X (X has no open search without a paid API key); Reddit (Reddit's search needs a registered app, so it is left out).

## Answers

### Agrees

- [[v-a8-QsBHoH94-01]] Solving any one robotics application today means building a whole company around it, with its own hardware, software and edge-case handling, which is why few robots have reached everyday life. (sp-chelsea-finn)
- [[v-a8-QsBHoH94-03]] Robotics has no easy large data source: human video has a body mismatch with robots and simulation lacks realism, so scale is needed but not sufficient for robots that generalize. (sp-chelsea-finn)
- [[v-a8-QsBHoH94-10]] Frontier models used as high-level planners for robots followed instructions and progressed on tasks far worse than a purpose-trained model, because they have weak visual understanding and little physical-world data. (unattributed)
- [[v-a8-QsBHoH94-11]] Large-scale real-world data is necessary but not sufficient for physical intelligence, and much more research is needed before robots are ready for the open world. (unattributed)
- [[v-cUdl-Cp-LWw-01]] Polished robot videos hide the field's reality: in practice research robots fail at most attempts, which is why capable home chore robots still have not arrived. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-02]] Under Moravec's paradox, tasks trivial for people such as picking up and stacking blocks stay very hard for robots, and grasping arbitrary objects remains a grand challenge for robotics. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-03]] Robot manipulation is hard mainly because of uncertainty in three places: imprecise control from cables and motors, limited perception, and unpredictable physics, with small errors compounding. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-04]] Depth sensors like lidar were a breakthrough but produce noise and holes on shiny or transparent objects, and touch sensors are still immature, so perception is no silver bullet yet. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-05]] Because hidden surface details like a grain of sand change how an object slides, an asteroid's path is easier to predict than a grasped object's motion, so robots remain clumsy. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-08]] Deformable objects remain hard: a cable-untangling robot reaches about 80 percent success, and earlier laundry-folding robots managed only three to six folds an hour. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-09]] Opening a shopping bag, easy for people, is tricky for robots; even after self-supervised training with fluorescent-painted bags, a robot succeeds only about half the time. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-10]] Sixty years on, robots still lack the manipulation skill humans take for granted; useful robots are coming, but slowly, and people will still be needed for many tasks robots cannot do. (sp-ken-goldberg)
- [[v-k1t2xyWMUdY-25]] Manufacturing iterates far more slowly than software; a developer who moved into it found it an order of magnitude harder, so physical automation is tougher than software people assume. (unattributed)

### Adds nuance

- [[v-Z8K-Np6HCWE-04]] Only about 10 to 20 percent of the economy is purely cognitive, so superhuman thinking alone would not cause a dramatic growth takeoff; the big prize, and investment, will be in automating physical work. (sp-anton-korinek)
- [[v-a8-QsBHoH94-04]] Today's largest real robot datasets are tiny compared with the robot data expected in coming years, so current robot learning is still at an early scale. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-01]] Screen-based AI can afford mistakes because a person makes the final call, but robots act directly on the world and are only valuable when fully autonomous, so they must err far less often. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-02]] Waymo passing a quarter of a million weekly driverless rides shows a learned system can act autonomously and be trusted in the physical world, giving hope for other physical AI. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-19]] Within just a few years robotics has moved from bespoke per-project training into an era of out-of-the-box generalist models comparable to the GPT and DALL-E era for language and images. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-20]] Startups already post-train these robot models for deployed work like laundry folding and warehouse packing, and the models adapt to drones, surgical robots and tractors. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-21]] Robotics probably won't get a ChatGPT-style overnight adoption because every user needs a physical robot, but ChatGPT-level robot capabilities look likely within the next few years. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-23]] Robotics' equivalent of internet-scale data is robot experience in real settings, gathered first by teleoperation and later mostly by deployed robots' own attempts, much as language models now generate synthetic data. (sp-chelsea-finn)
- [[v-cRZNwgvcWUg-24]] Human videos and captioned web images help, but nothing replaces a robot's experience on its own body, just as watching a tennis champion does not teach you to play. (sp-chelsea-finn)
- [[v-cUdl-Cp-LWw-06]] Warehouse order picking for e-commerce is a sweet spot for robots: demand keeps growing, every order differs, and the work is still done almost wholly by people who dislike it and quit often. (sp-ken-goldberg)
- [[v-cUdl-Cp-LWw-07]] Grasping robots built from university research now run 80 machines across the US sorting over a million packages weekly, real progress that still falls far short of a home robot. (sp-ken-goldberg)
- [[v-h2E5jDR5OsY-01]] Getting robots to perform impressive-looking tricks for a video is now fairly easy; the real gap is turning those demos into general-purpose robots that deliver value when deployed. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-02]] Being useful in the real world requires robots reliable enough to run autonomously for long stretches, and a task like espresso is hard because it needs forceful precise insertion, liquid handling and a sense of when to wait. (sp-chelsea-finn)
- [[v-h2E5jDR5OsY-18]] Robot models have moved within a few years from bespoke per-project training to out-of-the-box generalists, and partner companies now deploy them in warehouses, laundry folding and even excavators. (sp-chelsea-finn)
- [[v-k1t2xyWMUdY-22]] Weak evidence suggests capability doubling times are similar across domains, while current levels differ greatly, with vision and especially physical abilities far behind text. (unattributed)
- [[v-k1t2xyWMUdY-24]] Even compute-limited progress could turn into a tight loop if robots automate chip production, yielding a self-sustaining robots-plus-AI economy; whether robotics lags from data or hardware limits is unclear. (sp-joel-becker)
- [[v-k1t2xyWMUdY-27]] One participant expects robots building robots at mass-production scale to take far longer than people think, while the other notes GPT-2 was only 2019 and robotics may be at a similar early moment. (unattributed)
- [[v-k1t2xyWMUdY-28]] Training compute for robotics models grows at about the same rate as for language models but sits roughly two orders of magnitude lower, a gap whose closing could make robots much more capable. (unattributed)

## Depended on by

_Nothing depends on this yet._

## Where it's discussed on the web

Searched 2026-12-05 for: "physical ai vs digital ai", "robotics foundation models progress", "when will general purpose robots arrive".

### Asked

- [Ask HN: Billions of dollars in funding, but what's changed for robotics?](https://news.ycombinator.com/item?id=47216355) (Hacker News, Mar 2026, 9 points)

### Discussed

- [Humanoid Robots and the Gap Between Hype and Reality | Bloomberg Primer](https://www.youtube.com/watch?v=UQZooauU-FQ) (YouTube, Bloomberg Originals, 702,421 views)
- [Chelsea Finn: Building Robots That Can Do Anything](https://www.youtube.com/watch?v=a8-QsBHoH94) (YouTube, Y Combinator, 109,192 views)
- [Robotics Genius Predicts the Next Decade](https://www.youtube.com/watch?v=vWRIyiJ2x38) (YouTube, Joe Lonsdale, 80,028 views)
- [The New Industrialists | Physical AI vs. Digital AI: The Next Evolution in Robotics and Industry](https://www.youtube.com/watch?v=rdvtAQzx3jY) (YouTube, Microsoft Cloud, 385 views)
- [When Will We All Finally Have General Purpose Robots? (2501)](https://www.youtube.com/watch?v=FoEpmXYDslM) (YouTube, Intrepid Growth Partners, 24 views)
- [Sam Altman: "We Will Definitely Do a Humanoid." When Will OpenAI's Robot Reach Your Home?](https://www.youtube.com/watch?v=k1RFJTL5gfw) (YouTube, MyHomeBot, 12 views)
- [Are General-Purpose Robots One Year Away? | The FPM Breakdown](https://www.youtube.com/watch?v=ahDKnozWziY) (YouTube, First Principles Manufacturing, 7 views)
- [17 Digital vs Physical AI Part 3](https://www.youtube.com/watch?v=XN6sAlke3gA) (YouTube, Albert Tan, 0 views)
<!-- catalog:generated:end -->
