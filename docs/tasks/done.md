# Done

Finished work on the question catalog, moved here from the session's task list (first on
2026-11-29, for branch `phase1/vault`, PR #4). Open work is in `.claude/loop/question-catalog.md`. What each piece does is in `docs/CATALOG.md`; why the plan
looks the way it does is in `docs/plans/question-catalog.md`.

## Making the public repo safe
- Phase 0: private content cleaned out of the tracked files, and `make public-check` added.
- The old default password (`knowledge123`) moved out of scripts and docs.
- Private text scrubbed from git history (Omar's call), then the branches pushed.
- Licence made consistent: GPL v3 in both `LICENSE` and `pyproject.toml`.
- Nine old unit test failures that were hidden on main fixed.

## Picking the tools
- Two independent researchers on the tool picks (site builder, card renderer, speaker naming).
- One checker read both and wrote the combined recommendation.

## The catalog
- Phase 1: `vault/`, the note formats, `make vault-check`, the first draft questions.
- Key concepts: concept notes and their checker, then the matcher, concept pages and glossary.
- Phase 3: the question organiser (suggest, review on `vault/review.md`, accept or decline).
- Phase 5: a card per public claim, as a page and as PNGs at three sizes.
- Phase 7: `make catalog-export` for the social hub.

## Reading sources in
- Phase 2: the original-language caption track, which carries the speaker-change marks.
- Captions cut into ~60 s passages.
- A batch file of passages, each with its three closest catalog questions.
- The read step (the model writes claims) and the merge into `vault/claims`.
- Claims that repeat one already in the vault are spotted (`same_as`).
- Speakers named from the video's details and cues in the captions.
- NotePlan notes as a source, behind an approved-folders list.
- NotePlan folders: Omar named none, so none are read.

## The site
- The vault site built locally with Quartz 5.3.1 and added to the hub.
- First publish, online at https://blog.bytesofpurpose.com/knowledge-agents/.

## The agent and the stack (2026-11-29 to 2026-12-01)
- Phase 6: one agent, three runners (inprocess, sdk, cli), scored on the catalog evals.
- Phase 8: the old OpenAI-based path retired, its tests deleted with Omar's OK.
- PR #6 brought back and merged; tidy-mcp PR #1 merged.
- The Mac Studio switched to main and redeployed; the full eval run there.
- The deploy check no longer refuses because of untracked local folders (PR #15).
- Redeployed to the Studio after #14 and #15; its expired login re-copied with the new
  `make claude-agent-auth-seed-studio`; catalog evals 7 of 7 ($0.34). The retired `test`
  container removed from the Studio.

## The catalog, second stretch (2026-11-30 to 2026-12-01)
- Search resolves glossary names to the questions that use them.
- Benchmarks research (two researchers and a checker) became 15 glossary terms (PR #11).
- Jobs-automation research (two researchers and a checker) became the question
  q-share-of-jobs-agents-do.
- Omar accepted all 15 terms and all 16 questions (PR #13); the review page is empty.
- Web research for q-share-of-jobs-agents-do: 16 links, ranks 14th of 16 (PR #14).
- The GitHub Support purge of old PRs #1–#3 added to the waiting list.
- The loop prompt moved to `.claude/loop/question-catalog.md`, with `make loop-score` to measure
  each round.

## The loop, first rounds (2026-12-01)
- Read in two videos: an AI evals talk (gv4w23xYj-0, 14 claims) and IBM on AI agents
  (F8NKVhkZZWI, 9 claims), each with its speaker named. Answered questions went from 6 to 9 of 16.
- Read in two more: a Haystack talk on why not to trust LLM benchmarks (bOj-au2u5D0, 10 claims,
  speaker named) and MIT Sloan on AI coding and technical debt (4kXxgpZo7lE, 18 claims; its
  speakers' names are only in the captions, so they stay unnamed). Answered went from 9 to 11.
  Skipped 40uOUHpTkHs: an auto-generated two-voice podcast.
- Read in five more, one per question still unanswered (2026-12-02): Nathan Lambert's
  post-training lecture on RL vs fine-tuning (IwpYxANrpUs, 8 claims), a video on the data behind
  AI layoffs (YwVAutLjmxo, 15), Ian Bremmer on what AGI means (_P9UykEJ3eU, 6), small language
  models explained (nT8pZWK8I4U, 9) and a notebook walk-through on which jobs AI transforms
  (RlTgexaFKF8, 4). Answered went from 11 to 16 of 16, so loop task 1 is done. Three of the
  speakers stay unnamed (no name in the video's details). Skipped y1cgKcpjWqI (an auto-generated
  podcast) and 0Wwn5IEqFcg and 0D-tUgE-pS0 (no English captions). Seven new questions were
  raised; they go to the review page through the organizer.
- The organizer's third round put six suggestions on the review page (PR #22): one "answer this
  first" link and five new questions.
- A second source for four single-source questions (2026-12-02): IBM on whether RAG is still
  needed (UabBYexBD4k, 10 claims), Stanford CS336's scaling-laws lecture (Q15rhEWZPQ4, 14 new
  and 1 repeat), a video on four kinds of agent loop (4LINhsEZEDI, 6) and an AGI explainer
  without hype (BTQhhj0NLe0, 13). They add second sources for long context vs retrieval,
  scaling, human in the loop and what counts as AGI. Martin Keen is named on the IBM and agent
  loop videos. The Stanford lecturer is Tatsunori Hashimoto, but his claims stay unnamed because
  students' questions are mixed into the one caption turn. The AGI explainer names no one.
- Round 4 (2026-12-02): the organizer put two more new questions on the review page (s-011, AI
  jobs created vs lost; s-012, building a system around a model vs fine-tuning it). Second
  sources for two more questions: Paul Brzozowski on whether AI layoffs pay off (Xx4pGPgTifc, 7
  new claims and 1 repeat of the Klarna story) and Gabe Goodhart's All Things Open keynote on
  local vs frontier models (sf5g7ebcW0Y, 5 claims). Skipped PeWRX6QMsYo (private) and
  zHayaOYfnQw (unavailable) (PR #24).
- Round 5 (2026-12-02): the last two single-video questions got a second video. Andrej Karpathy
  on why reinforcement learning is weak (36OBX5lQjGc, 6 claims, named) for RL vs fine-tuning, and
  a video on whether LLM benchmarks are reliable (84BmDgJJiVQ, 7 claims; the speaker's name is
  only said aloud, so unnamed). Benchmark contamination now matches two claims through hidden
  aliases. One new proposed question: can models learn from reviewing each step of their own
  attempts, rather than from a single reward at the end?
- Round 6 (2026-12-02): Geoffrey Hinton's clip on which jobs AI will take (7c1xhcV9QqU, 10
  claims, named; Steven Bartlett named as host). It gives the jobs question its first named
  speaker, and layoffs and human-in-the-loop their second. The video's description misspells
  both names; the speaker notes were corrected by hand. Two new proposed questions: will AI
  create enough new jobs to replace the ones it removes, and when will superintelligence arrive.
- Round 7 (2026-12-02): three more videos. Maddy Zhang on small local models (6hQL9dbnNqA, 9
  claims, named "Maddy" because only her first name is in the description), Jo Van Eyck on AI
  and developer productivity (MLSs8Asmthk, 20 new claims and 1 repeat; unnamed, his name is only
  the channel's), and Gary Marcus with Steve Eisman on the limits of scaling (aI7XknJJC5Q, 22
  claims, both named). Questions with two named speakers went from 10 to 14 of 16: small
  models, scaling, the share of jobs and AGI. Six new proposed questions, among them why models
  hallucinate, whether AI investment is a bubble, and how long it takes a developer to get
  productive with AI tools. The channel-name rule went on the waiting list.
- Round 8 (2026-12-02): three more videos, each with its speaker named. Gagan Biyani, CEO of
  Maven, interviewed on AI and work (CkA1zF6QB-s, 11 claims), Percy Liang's CAIS 2026 keynote on
  open models and scaling (m5pn6XH9rdM, 16 new claims and 1 repeat), and Sebastian Bordt's talk
  on benchmark data contamination (T9Y5-rngOLg, 3 claims). Software work and trusting benchmarks
  got their second named speaker. Skipped kwkdKirqi6s (a Percy Liang interview with no
  speaker-change marks). Eight new proposed questions, among them whether a CS degree is still
  worth it, what makes a model truly open source, and how long a model remembers data it saw
  once (PR #28).
- The organizer's fifth round (2026-12-02) put three more new questions on the review page:
  why models make things up (s-013), whether AI investment is a bubble (s-014), and whether
  models build an inner model of the world (s-015). It skipped the rest of rounds 7 and 8's
  raised questions as already covered, too narrow or passing remarks (PR #29).
- The loop prompt rewritten as the one place for the goal, the open tasks, the measures, what the
  loop may do alone and when it stops (PR #31).
- The main number measured directly: `make loop-score` now writes `named_two`, the accepted
  questions answered by two or more named speakers (16 of 16).
- Drawing every card no longer loses the set to one Chrome crash: a failed draw is tried once
  more, only the failed card is deleted, unchanged cards are reused and four are drawn at a time
  (`docs/issues/card-drawing-crash.md`).
- A local review page, `/decide` on the comment server (port 7140), with a Yes and a No button
  for each open suggestion and each proposed question or term; a press arrives as a page comment
  and the loop makes it (PR #33). Never in the public build.
- Omar's first answers from that page (2026-12-02): yes to s-005 and to nine new questions
  (s-006 to s-008, s-010 to s-015), no to s-009 on when AGI arrives (PR #35).
- A channel name now counts as the speaker's name within Omar's limits (2026-12-02): a full
  personal name, one voice (one turn, one speaker, no sign of a guest or interview), and the
  speaker introducing themselves by it in the captions; the channel's spelling is saved (PR #34).
  It does not reach the two videos it was meant for: neither speaker says their full name in the
  captions. Jo Van Eyck's (MLSs8Asmthk) stays unnamed; Maddy Zhang's (6hQL9dbnNqA) keeps "Maddy",
  the first name its description spells.
- The Studio runs the current vault (main at e7d97b7, 2026-12-02): `make verify` passed 10 of 10
  and the catalog evals passed 7 of 7 ($0.92). The first try failed every case with HTTP 500;
  the agent's log said only `claude -p exited 1: no stderr`, and copying this Mac's login over
  (`make claude-agent-auth-seed-studio`) fixed it. The end-of-stretch step now says to point the
  evals at the Studio's Tailscale name, since their default address is this laptop.
- The social hub can read the catalog export (social-presence-hub #295, opened 2026-12-02 for
  Omar to merge): `make ai-catalog [Q=<id>]` there lists questions by rank and each video claim
  with its timestamped link and card, and stops with `make catalog-export` as the fix when the
  file is missing or its format changes. Tried on the real file: 25 questions, 288 claims.
- The chat agent's error now carries the reason `claude -p` gave when it exits with no stderr
  (PR #38, waiting for Omar because it touches the agent server).
- Round 9 (2026-12-02): two more named voices for "when does a long context window replace
  searching for the right documents?", the most contested question. Kuba Rogut of Turbopuffer on
  whether RAG is dead (UM6sFg_jdlE, 10 claims) and Jeff Huber of Chroma on context and search
  (RvkbPPZbPgc, 6 new claims and 1 repeat of Rogut's first). It now has 4 separate speakers.
  Three new proposed questions about how coding agents should find code: search fresh each
  session or use a prebuilt index, files and bash tools or a database, and when grep is enough.
- The organizer's sixth round (2026-12-02) put three more new questions on the review page: should
  an agent search files directly or use a prebuilt index (s-016, folding round 9's three), are the
  power and water costs of AI data centers worth it (s-017), and does grading each reasoning step
  beat grading only the final answer (s-018).
- Section summaries date a regular note by its file's time (PR #41).
- Round 10 (2026-12-02): first sources for the nine questions Omar accepted from the decide page.
  Seven videos, all merged clean: Sam Bhagwat on workflows vs agents (8SUJEqQNClw, 9 claims), a
  news explainer on why models make things up (lcl0eYM0w_w, 10, no one named), Fernando Rejon
  Barrera and Eric Pugh on who should grade evals (kIvjiH8yJoU, 15), Lyn Alden on whether AI
  investment is a bubble (4e3Gd7CruCU, 16), Jon Krohn on entry-level hiring (IhizZJBfJCY, 10), Yann
  LeCun on world models (72Xj8k5WQX4, 28) and Avi Goldfarb on jobs created vs lost (SHiZJf6hfjk,
  39 merged; 4 refused because their times fell outside their passage). Seven new speakers.
  Skipped Li2Vuc1nd5g (unavailable) and GZaFstiLM4E (private). Eleven new proposed questions went
  to the organizer. Then two one-voice talks on technical debt from AI-written code
  (S5kQRgJ-iug, 13 claims; HA81b7XgmRw, 19), so that question has its first answers; neither
  speaker could be named (the channel name was never said aloud, or was a brand).
- Round 11 (2026-12-02): a second named voice for the five accepted questions that had fewer than
  two. Web research first for all five (23 to 47 links each), then nine videos whose title or
  personal channel names the speaker: Ed Zitron (4gBGRsR7d48, 75 claims) and John Hempton
  (GY5YyPLfqp0, 51) on the investment bubble; Richard Sutton (21EYKqUsPfg, 35) and Alex LeBrun with
  three news hosts (MKNbDYlFCFA, 21) on world models; Margaret-Anne Storey (WJ-GMcvg1fs, 39) and
  Bill Harding (AHajtuV2h8k, 23) on technical debt; Adam Kalai (0dRouBLcvMs, 29) and Ofer
  Mendelevitch (Iif64GuH5m4, 6) on why models make things up; Sabrina Ramonov (xqcl9dAAkC0, 13) on
  workflows vs agents. All five now have 2 to 4 named speakers. Twelve new speakers; Zitron's
  host was left unnamed because the details give only a first name. Two claims refused (a time
  outside its passage, a repeat of a claim the batch had not offered). 23 new questions raised.
- The organizer's seventh round (2026-12-02) put four suggestions on the review page: read
  entry-level hiring after the share of jobs agents can do (s-022), and three new questions: how
  much access to company systems an agent should get (s-023), whether leaning on AI weakens
  people's own thinking (s-024), and whether AI must keep learning after deployment (s-025). Six
  raised questions on AI safety were left out because no theme fits them yet.
- Omar's yes (2026-12-03, decide page) to s-022..s-025 and to the six proposed questions: agent
  file search or index, income inequality, data-center power and water, open models catching up,
  skills to build, and step rewards. The three new questions from s-023..s-025 start as proposed.
- Omar's answers (2026-12-04, in chat): accepted the three new questions from s-023..s-025; a new
  safety theme (t-safety) for the AI safety questions sources keep raising; roles for the 16
  older questions as proposed. Every question now has a role; the three new ones were tagged by
  the same rule (agent access and learning after deployment: architect; weakens own thinking:
  philosopher). CLAUDE.md now says how decisions are handled: one task and one question each.
- Round 12 (2026-12-04): first answers for the three questions accepted that day. Web research for
  each (37, 25 and 24 links kept), then eight videos: Alexander Darby (fKfwYXFJbKI, 18 claims) and
  Julien Simon (u5u_JvUysqA, 10) on how much access an agent should get; Advait Sarkar
  (3lPnN8omdPA, 12), Charlie Gedeon (m8WomdCLBqE, 8) and Sabine Hossenfelder (H3_6sRXr16M, 7) on
  whether AI weakens people's own thinking; Dario Amodei (Z0x99Uu4rJc, 7), Ilija Lichkovski
  (loXZk5uYWLE, 23) and Rohan Anil (AQZF_jJeMJs, 24) on learning after deployment. Six new
  speakers; Simon and Hossenfelder were left unnamed (neither says their full name aloud and the
  details don't spell it), as were the hosts named by first name only. 13 new questions raised.
- Omar's yes (2026-12-04, in chat) to the organizer's four safety questions s-026..s-029: the
  biggest real-world risks, misuse and cyberattacks, safety guarantees, and whose values. All four
  accepted under t-safety (risks and values: philosopher; misuse and guarantees: architect).
- Round 13 (2026-12-04): first answers for the four safety questions. Web research for each (26 to
  49 links labelled), then six videos: Yoshua Bengio (qe9QSCF-d88, 13 claims) on the biggest
  risks; Adi Irani (qVET1vD3NtQ, 6) and Mustafa Suleyman with Ina Fried (-IHgoWzVN2U, 21) on
  misuse; Marta Kwiatkowska (rl8OaCS4Sq8, 15) and Stuart Russell with Roman Yampolskiy
  (ot_xLPW13cM, 54) on safety guarantees; Adrian Rosebrock (9r_m7KbYMFI, 15) on whose values.
  Hinton's and Luccioni's TED talks were skipped (no English automatic captions). Two Russell
  claims refused (times outside their passage). 14 new questions raised.
- Speaker naming: a talk with no speaker-change marks is one caption turn, so a host's or
  audience's questions at its end kept the whole talk unnamed (Bengio, Kwiatkowska, Rosebrock this
  round). The speaker-namer may now give `until_words`, the second voice's first words; the merge
  ends the speaker's span where the cached captions say them once, else refuses it. Bengio is now
  named on 11 of 13 claims, Kwiatkowska on 15 of 15. Rosebrock's video goes back and forth all
  through, so it stays unnamed. `name_speakers.py --prepare` also removes an earlier answers file,
  since the agent may not read it and so can't overwrite it.
- The organizer's eighth round (2026-12-05) put four new questions on the review page, from what
  rounds 12 and 13 raised: an independent safety check before release (s-030), slowing the race
  (s-031), agents obeying instructions hidden in what they read (s-032), and chatbots that flatter
  users (s-033). Near-repeats, one-source remarks and a declined AGI-timing question were left out.
- Omar's yes (2026-12-05, in chat) to s-030..s-033. All four accepted: safety check before release
  and slowing the race (philosopher), agents obeying hidden instructions (architect, Agents in
  practice), chatbots that flatter users (practitioner).
- Round 14 (2026-12-05): first answers for the four questions accepted that day and for agent
  file search vs an index. Web research for all five (26 to 54 links labelled), then nine videos,
  198 claims: George He (X4w2Pkz5tDY), Roudy Khoury (pj4V994ub-Y) and Leonie Monigatti
  (ynJyIKwjonM) on agent search; Diyi Yang's Stanford lecture (svGRZtwuUs4) on hidden
  instructions; Alok Kanojia with Andrew Huberman (sqYLH72eCg0) on flattering chatbots; Patricia
  Paskov (HPf3LeUWnxw) and Carina Prunkl (PB_y2A_K-18) on a safety check before release; Batya
  Ungar-Sargon and Robby Soave (g1bqJPEGWHE), and Dario Amodei with Jo Ling Kent (vBoKkUQuNJ8), on
  slowing the race. Eleven new speakers. Nine claims refused (times outside their passage). Three
  turns the namers called guesses were dropped by hand, and a speaker the namer listed with no
  turns is now dropped by the merge instead of getting an empty page.
- The organizer's ninth round (2026-12-05) put six suggestions on the review page: read agent
  access after hidden instructions (s-034), and five new questions: models acting to avoid
  shutdown (s-035), AI creativity (s-036), chatbots and mental health (s-037), many agents working
  together (s-038), and AI consciousness (s-039).
- Omar's answers (2026-12-05, in chat) to s-034..s-039: yes to all six. Agent access is now read
  after hidden instructions; five new accepted questions: models acting to avoid shutdown
  (architect), AI creativity (philosopher), chatbots and mental health (practitioner), many agents
  together (architect), and AI consciousness, kept under Safety and risk at Omar's choice
  (philosopher).
- Round 15 (2026-12-05): first answers for the five questions accepted that day. Web research for
  all five (41 to 89 links labelled), then ten videos, 151 claims: Tristan Harris with Megyn Kelly
  (qfg6aB3mDxA) on models acting to avoid shutdown; Fei-Fei Li with Andrew Huberman (T_vn-WmQ2OI),
  a TED-Ed lesson by Gil Weinberg (Rh9vBczqMk0) and Adam Savage (9CX6Sx_Z3ow) on AI creativity;
  Eugenia Kuyda (-w4JrIxFZRA) and Paul Bloom (ny26teC-4bU) on chatbots and mental health; Luke
  Alvoeiro of Factory (ow1we5PzK-o) and Michael Ryan's Stanford lecture (TlX_ft_PQIM) on many
  agents together; Anil Seth (BzvsYe60epQ) and David Chalmers (-BcuCmf00_Y) on AI consciousness.
  Eight new speakers; 90 of the 151 claims are named. Chalmers's talk sits in one caption turn that
  opens with the host, so it stays unnamed; the TED-Ed lesson may be read by a narrator, so it does
  too. Thirteen claims refused (times outside their passage).
- The organizer's tenth round (2026-12-05) put three suggestions on the review page, from what
  round 15 raised: read hidden instructions after safety guarantees (s-040), and two new questions:
  whether looking inside a model or its reasoning can catch unsafe behaviour early (s-041), and
  whether AI building better AI sets off runaway progress (s-042).
- Omar's yes (2026-12-05, in chat) to s-040..s-042. Hidden instructions are now read after safety
  guarantees; two new accepted questions: looking inside a model to catch unsafe behaviour
  (architect, Safety and risk) and AI building better AI (philosopher, What drives better models).
- Speakers (2026-12-06): a talk that opens with a host's introduction in the same caption turn can
  now be named with `from_words`, the speaker's own first words, the start-side twin of
  `until_words`. David Chalmers is now named on 15 of 21 claims (the rest are the audience Q&A),
  and Anil Seth on 19 of 22 (from 16).
- Round 16 (2026-12-05): first answers for the two questions accepted that day (looking inside a
  model to catch unsafe behaviour, and AI building better AI). Web research for both (37 and 53
  links kept), then seven videos, 188 claims: Neel Nanda (0704iLc55Fs), Anthropic's
  interpretability team, Josh Batson, Emmanuel Ameisen and Jack Lindsey (fGKNUvivvnc), David
  Louapre (G85qi0_17YE), Ryan Greenblatt (-RXD4bTuFTo), Andrej Karpathy with Sarah Guo
  (kwSVtQ7dziU), Nick Bostrom (1WcpN4ds0iY), and Sarah Wang with Mark Chen and John Schulman
  (h_aA1-R70E8). Eleven new speakers; 108 of the 188 claims are named, none refused. On the
  Anthropic video the namer placed later turns by back-references alone; those were cut by hand
  before the merge, keeping only the three self-introductions and one answer to a question asked
  by name.
- The organizer's eleventh round (2026-12-05) put four new questions on the review page, from what
  round 16 raised: whether skill learned on checkable tasks carries over to open-ended work
  (s-043), how far robots and other physical AI lag behind screen-based AI (s-044), whether anyone
  holding an open model's weights can strip out its safety training (s-045), and whether training
  against caught misbehaviour teaches a model honesty or better hiding (s-046).
- Omar's yes (2026-12-05, in chat) to s-043..s-046. Four new accepted questions: whether skill
  learned on checkable tasks carries over to open-ended work (architect, What drives better
  models), how far physical AI lags screen-based AI (philosopher, What drives better models),
  whether open weights let anyone strip out safety training (architect, Safety and risk), and
  whether training against caught misbehaviour teaches hiding (architect, Safety and risk).
- Omar's yes (2026-12-05, in chat) to s-043..s-046 was applied; then round 17 (2026-12-05) gave
  the four new questions their first answers. Web research for all four (6, 9, 19 and 14 links
  kept; Reddit refused every search with HTTP 403 and is logged as not checked), then five videos,
  71 claims: Will Brown of Prime Intellect (AQv3qRCG6Gw) on reinforcement learning without
  checkable rewards; Chelsea Finn (a8-QsBHoH94) on general-purpose robots; Yoshua Bengio
  (gSAYmPY7YYY) on open-weight models and safety; Stefan Heimersheim (qRcRrdtQcNY) and Pranay
  Mahendrakar (KaMqK-YZUOg) on whether training against caught misbehaviour teaches hiding.
  Mahendrakar's video narrates his own paper in an AI recreation of his voice; it is named as his.
  Four new speakers; 68 of the 71 claims are named. Three claims refused for copying 10+ words.
  The Finn talk is cut where a sponsor ad breaks in; the part after the ad stays unnamed.
- The organizer's twelfth round (2026-12-05) put four suggestions on the review page, from what
  round 17 raised: two new questions, whether models learn to game their training rewards and
  whether that can be caught (s-047), and whether a conscious AI would deserve moral consideration
  (s-048); and two "answer this first" links: small local models after open models catching up
  (s-049), and the safety check before release after what counts as an eval (s-050).
- Omar's yes (2026-12-06, in chat) to s-047..s-050. Two new accepted questions: whether models
  game their training rewards and whether that can be caught (architect, Safety and risk), and
  whether a conscious AI would deserve moral consideration (philosopher, Safety and risk). Small
  local models are now read after open models catching up, and the safety check before release
  after what counts as an eval.
- When to stop adding questions (2026-12-06, Omar's pick: saturation). Each organizer round now
  counts the newly raised questions as new or already covered (`catalog/saturation.py`,
  `.claude/loop/saturation.json`); after two rounds in a row at 80%+ covered, new-question
  suggestions close and the loop works on second speakers, thin questions and the evals. Baseline
  written with the 166 questions raised so far. See `docs/issues/question-catalog-stop-adding-questions.md`.
- Round 18 (2026-12-06): every accepted question now has claims from two named speakers (55 of
  55). Web research for the two new questions (whether models game their rewards, and AI moral
  status), then thirteen videos, 207 claims, 161 named: Rory Greig (Rz1KrpuMU30) and Lifu Huang
  (UYAfS9xy5Tw) on reward hacking; Roger Dearnaley (g6pOGrwjSs8) and Jeff Sebo (xSObDUMzlKs) on
  AI moral status; John Robert (ayF1OJEU8mA) on indirect prompt injection; Mantas Mazeika
  (CPRS8Ng764Y) and Stephen Casper (VWk3o3G4ym8) on stripping safety from open models; Chelsea
  Finn (h2E5jDR5OsY), Sergey Levine (qLgGYhZJkVs) and Ken Goldberg (cUdl-Cp-LWw) on robots;
  Nathan Lambert (jQcsVk0KWiQ) on whether reasoning skills carry beyond checkable tasks. Two
  stay unnamed: Simon Willison's prompt injection talk (FgxwCaL6UTA), because the captions
  misspell his name where he introduces himself, and Seth Chandler's lecture (NA87QSvue6Q),
  where neither the details nor the words give his name. Ten new speakers. Three claims refused
  (two for copying 12+ words, one with its time outside its passage).
- The organizer's thirteenth round (2026-12-06), the first one measured for saturation: of 23
  newly raised questions, 22 were already covered (96%). Three suggestions on the review page:
  read whether training teaches hiding after whether models game their rewards (s-051), read
  whether AI builds better AI after whether skills transfer beyond checkable tasks (s-052), and
  one new question, whether the most capable models should be released with open weights
  (s-053). One more round at 80%+ closes new questions.
- Omar's yes (2026-12-06, in chat) to s-051..s-053. Whether training teaches hiding is now read
  after whether models game their rewards, and whether AI builds better AI after whether skills
  transfer beyond checkable tasks. New accepted question: whether the most capable models should
  be released with open weights (philosopher, Safety and risk).
- Round 19 (2026-12-06): the new open-weights question has its first answers and two named
  speakers, so all 56 accepted questions have two. Web research kept 3 links (Reddit refused
  with HTTP 403). Stephen Casper's (VWk3o3G4ym8) and Mantas Mazeika's (CPRS8Ng764Y) talks were
  read again with the new question offered: 5 new claims, 9 already had, 1 refused for a time
  outside its passage. `prepare_batch.py` now removes a video's earlier answers file when it
  writes a fresh batch, as `name_speakers.py --prepare` already did: the claim reader may not read
  the old file, so it could not overwrite it on a re-read.
- `make lm-studio-tunnel` sends an ssh keepalive, so a dead tunnel exits instead of hanging and
  can be restarted (PR #19, de72555b). Recorded 2026-12-07 when the session's task list was archived.
- **Round 20 (2026-12-10): benchmark talks and third voices for thin questions.** 11 videos, 216
  claims, all gates clean. Benchmark talks: Ofir Press on SWE-bench, François Chollet on ARC-AGI,
  Joel Becker on METR, a fireside chat on Humanity's Last Exam (one turn, three voices, so
  unnamed). Unmatched concepts went from 13 to 9: ARC-AGI, Humanity's Last Exam, Chatbot Arena and
  benchmark saturation now match. Third named voice for q-agent-hidden-instructions (Simon
  Willison) and q-physical-ai-lag (Chelsea Finn), more for q-chatbots-mental-health (Candice
  Thompson, Andy Blackwell). Robert Long (moral status) and the two reward-hacking videos stayed
  unnamed: voices alternate inside one turn, or the name is never written out. `prepare_batch.py`
  now ranks passages with one numpy matrix (`catalog.match.Index`) instead of plain-Python
  cosines, which took about 20 minutes a video at 1,800 claims and logged nothing; it now logs
  `rank_start`/`rank_end`. 90 passages against 1,900 claims: 0.4 s.
- **Organizer round 14 and Omar's yes to s-054..s-057 (2026-12-10).** Saturation reached: the 19
  newly raised questions were all covered (100%), the second round in a row at 80%+, so
  new-question suggestions close from the next round (PR #78). Omar said yes to all four:
  q-ai-power-few-labs (philosopher), q-model-made-training-data (architect) and
  q-oversee-smarter-ai (architect) are accepted, and q-what-counts-as-agi now reads after
  q-what-counts-as-eval. Each new question needs two named speakers next.
- **Round 21 (2026-12-10): two named speakers for the three new questions.** 7 talks, 154
  claims. q-oversee-smarter-ai: Sophie Bridgers and Sam Bowman; q-ai-power-few-labs: Daron
  Acemoglu and Anton Korinek; q-model-made-training-data: Loubna Ben Allal, Marah Abdin and Robert
  McHardy. Paul Christiano's Hinton Lecture added 66 claims and 7 more named speakers. Every
  accepted question now has two named speakers. Bowman's talk first came back with no claim on
  the oversight question: it was never in any passage's top 3. `prepare_batch.py --offer <id>`
  now adds a chosen question to every passage's candidates; the re-read gave 21 claims on it. The
  description spells "Sínead Bovell"; her own channel spells "Sinead Bovell", which the note uses.
- **Web research for the 12 unresearched questions (2026-12-10).** Every accepted question now has
  a `vault/research/<id>.yaml`: 271 links kept of 585 found, judged asks, discusses or answers.
  Reddit still says "couldn't check" (open task 5).
- **Reddit through its API, behind a switch (2026-12-10).** `research.py` searches Reddit with an
  app's client credentials (read-only) instead of the anonymous `search.json`, which Reddit
  refuses with 403. Off until `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET` are set; until then
  Reddit stays "couldn't check" and names the fix. Registering the app waits on Omar.
- **Omar: leave Reddit out (2026-12-10).** Reddit is not searched; question pages list it under
  "Not searched" with X, not "Couldn't check". The API code from PR #82 is removed (it stays in
  that PR's history).
- **Omar: one more reading round on the 9 unmatched benchmark concepts (2026-12-10).** Talks about
  SWE-bench Verified, GAIA, OSWorld, tau-bench, Terminal-bench, GDPval, METR's time horizon and
  pass@k; whatever is still unmatched comes back to Omar.
- **Round 22 (2026-12-10): every glossary concept now matches a note.** Omar chose one more
  reading round on the 9 unmatched benchmarks. 9 talks, 184 claims, each batch offering
  q-benchmarks-trusted (`--offer`). SWE-bench Pro 10, Verified 8, GAIA 11, GDPval 7, tau-bench 7,
  Terminal-bench 5, OSWorld 2, METR time horizon 1, pass@k 1: unmatched 0. New named speakers:
  Mia Glaese, Olivia Watkins, the SWE-bench Pro team (Brad Kenstler, Chetan Rane, Edwin Pan, Jeff
  Da), Mengqi Yuan, Pedram Razavi, Alex Shaw and Ryan Marten. Three narrated or unnamed videos
  (METR's paper read aloud, pass@k, GDPval) stay unattributed.

- **Round 23: a third named voice for every question** (2026-12-10). `scripts/loop_score.py` now
  logs `named_three`, and `--thin N` lists the N top-ranked questions with fewer than 3 named
  speakers. Three were short of three named voices: q-ai-moral-status, q-model-made-training-data and q-release-open-weights. Three talks read with `--offer`:
  Soenke Ziesche on PRISM (32 claims), Joël Niklaus on synthetic pretraining data (40) and
  Michelle Giuda on Bloomberg Tech (7). named_three is now 59 of 59. Joshua Shepherd's
  "Philosophical Vulcans" was read and taken out again: two unnamed hosts summarise his paper, so
  it went on the skip list.
- **Why the Studio login ran out after deploys** (2026-12-10). The login survives a deploy (named
  volume). The copied login most likely dies because this Mac renews the shared refresh token.
  PR #86 (waits for Omar) passes a long-lived `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token`;
  until it is set, the loop re-seeds before each eval run. `docs/issues/studio-login-expires.md`.
- **Trends over time** (2026-12-10). `research.py merge` keeps the run it replaces under `runs`
  (date, search terms, each site's match count, link count). A question page then says rising,
  falling or steady since the earlier run, when both used the same search terms; only the sites'
  own match counts are compared, since kept links are capped per term. No page shows it yet: all
  59 questions were researched in the past week, so the loop re-runs research monthly (task 4).
- **The social hub reads the current catalog** (2026-12-10). Hub PR #295 had been folded into hub
  #302 and merged on 2026-12-03, at Omar's ask; the loop kept listing it as waiting. The hub's
  reader opens the main checkout's export, which every stretch had left at 31 questions and 756
  claims. Fast-forwarded the main checkout, copied the cards and exported again: the hub reads 59
  questions and 2,459 claims, each with a card. The end-of-stretch steps now refresh it. All five
  "done" conditions hold.
- [x] **Decided, 2026-12-12: no NotePlan folders for now.** Omar chose not to add any folder to
  `config/noteplan_sources.yaml` yet, so no folder names are published and the catalog stays
  videos only. Loop task 3 is parked until he adds one; don't ask again before then.
- [x] **Decided, 2026-12-12: the hub keeps using claims as video evidence only.** No hub PR to
  show claims or cards on a post's page.
- [x] **Decided, 2026-12-12: the Studio agent stays on the copied subscription login.** Omar
  chose not to set a `claude setup-token` login; it stays documented as the option. `make deploy`
  now copies the login fresh after every deploy (`SEED=0` skips it), and the loop copies it again
  before the evals (`docs/issues/studio-login-expires.md`, PR #86).
