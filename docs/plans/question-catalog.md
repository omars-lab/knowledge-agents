# Plan: turn knowledge-agents into a question-first AI knowledge catalog

## Context

Today this repo answers questions about private NotePlan notes through a chat page. Omar wants it
to become an **AI knowledge catalog** that feeds his social presence hub, and the knowledge hub
itself. What that means, in his words and the decisions made while planning:

- **Questions are the spine.** The catalog is indexed by the key questions the AI industry is
  asking. Each source is attached to the questions it answers **because of what is said in it, not
  its title**. Questions are grouped, ranked, and linked by "answer this one first" dependencies.
- **Two kinds of source: YouTube videos and NotePlan notes.** Both go through the same steps.
- **An Obsidian vault folder** in this repo holds the notes and their cross-links (decided: `vault/`
  in this repo; markdown is the source of truth).
- **A site he can share**, built from the vault.
- **Skills** that take a YouTube link: get the transcript, name the speaker, find what is new
  compared with the catalog, make timestamped links, and draw shareable cards that link back.
- **The agent moves fully to Anthropic's agent SDK**, with two ways to run it: the SDK, and
  `claude -p` (Claude Code run from the command line without a chat window).
- **Slim the stack** (decided): retire the older OpenAI-library API, its proxy and its checks;
  keep the search index, the local embedding model and the Claude agent.

### Three facts found while planning that shape the plan

1. **This repo is public on GitHub** (`omars-lab/knowledge-agents`, checked with `gh`). It already
   holds private text: `evals/model_config/datasets/summarization.json` has real note text with
   work meeting notes and customer names; `evals/model_config/results/`, the `notebooks/`, and
   `chat/demo.js` hold personal paths. This is fixed first (Phase 0).
2. **`claude -p` cannot use the agent's current tools.** They are registered inside the SDK's own
   process (`create_sdk_mcp_server` in `claude_agent/tools.py:670`), and the docs say that kind of
   server "runs in-process inside your application". So the tools become one small stand-alone
   tool server that both runners start.
3. **Most of the video pieces already exist in sibling repos.** Reuse list below. Nothing on this
   Mac names speakers or finds "only what is new"; those are the genuinely new parts.

### Needed from Omar (asked once, work continues around them)

| Need | Checked | Holds up | Meanwhile |
|---|---|---|---|
| Run `! sudo xcodebuild -license` (optional now) | `/usr/bin/git` fails with exit 69; the Command Line Tools copy at `/Library/Developer/CommandLineTools/usr/bin/git` works | nothing, as long as sessions call that copy | commits use the Command Line Tools git |
| Which licence is meant: the `LICENSE` file is GPL v3, `pyproject.toml` says MIT | both files read | nothing | left as is |
| Say whether to scrub the private note text from git **history** too (rewrites public history, cannot be undone) | file is tracked in a public repo | nothing; Phase 0 removes it from the current tree either way | — |
| OK the first publish of the shared site | — | Phase 4's last step | site is built and viewed locally |
| OK deleting the old API's tests (Phase 8) | project rule: never remove tests without discussion | Phase 8 only | — |
| Name the NotePlan folders the catalog may read (they go in `config/noteplan_sources.yaml`, which is public, so each folder name is public) | the list is empty; `make note-prepare` refuses every note (2026-11-30) | Phase 2's "one approved note" check, and every NotePlan claim | the note path was run end to end on a made-up folder and a copy of the vault |

## How the catalog is organised

```
vault/                         Obsidian vault, in git, public
  questions/<slug>.md          one note per question  (the index)
  claims/<source-id>-<nn>.md   one note per knowledge tidbit
  sources/videos/<id>.md       one note per YouTube video
  sources/notes/<slug>.md      one note per NotePlan note that was approved for sharing
  speakers/<slug>.md
  themes/<slug>.md             a group of questions, in reading order, with a dependency diagram
  index.md                     top questions by rank
  private/                     git-ignored; same layout; Obsidian shows it, git and the site never do
```

**Question note** (frontmatter is the data; the body is written for a reader):
`id`, `question`, `theme`, `status` (open / partly answered / contested / settled),
`depends_on: [ids]` each with a one-line reason, `asked_by` (who raised it: source id + timestamp),
`weight` (Omar's own 0–3), `state` (proposed / accepted). Generated sections between markers list
the claims that answer it (grouped: agrees / disagrees / adds nuance), what depends on it, and its rank.

**Claim note**: `statement` (a paraphrase, in our words), `source`, `start_seconds`/`end_seconds`
(videos) or heading path (notes), `speaker`, `answers: [question ids]` with `stance`,
`new: true | same_as: <claim id>`, `link` (`https://www.youtube.com/watch?v=<id>&t=<sec>s`).
At most one quote under 15 words, as the social hub's video rule already says.

**Rank of a question** (computed, shown with its reasons, never hand-edited): how many separate
speakers raise it, how many other questions depend on it, how contested its answers are, how
recent, plus Omar's `weight`. Formula lives in one function with a unit test.

A claim from a NotePlan note has no timestamp and no video link: it carries the note's heading
path instead, and its card links to the claim's page on the site.

**Rules a checker enforces** (`make vault-check`, also in the pre-commit hook and CI):
every id in frontmatter resolves; no dependency cycles; every claim answers at least one question;
a video claim carries a timestamp, a note claim carries a heading path; generated sections are
current; no public note points at a private one; no file under `vault/` (outside `private/`)
contains `/Users/`, an email address, a NotePlan path, or a raw transcript. Fails loudly, naming
the file and the fix.

The "timestamp really exists in the transcript" rule needs the cached transcript, which is outside
git. The merge step runs it on the Mac and writes `verified_at` and a hash of the passage into the
claim. CI checks that marker is present and prints which rules it could not run itself, so a
skipped rule never reads as a pass.

**One rule for public and private.** Every note has a `visibility` (public or private), also stored
on its search-index entry. Everything a reader could see is built from public notes only: generated
sections, rank, `index.md`, `same_as` targets, the site, cards and the export for the social hub.
Private notes can point at public ones, never the other way.

### NotePlan as a source, safely

NotePlan holds private and work notes, and the vault is public. So:

- Only folders and tags on an **allow-list** (`config/noteplan_sources.yaml`) are ever read as
  sources. Work folders are never on it; the reader refuses a path that is not listed.
- Everything taken from a NotePlan note is written to `vault/private/` first (git-ignored).
- `make vault-promote NOTE=<path>` moves one note into the public vault after the checker passes
  and Omar has read it. Nothing is promoted automatically.
- Reuse: `src/knowledge_agents/notes/parser.py::read_noteplan_file`, `notes/filter.py::should_skip_file`,
  `notes/traversal.py`, and `utils/delta_tracker.py::compute_delta` (which notes changed).

### Matching by content and finding what is new

One pipeline for both source kinds, split so scripts do the exact parts and the model does the reading:

1. **Prepare** (script): fetch and cache the source outside git, cut it into ~60-second passages
   (videos) or sections (notes), and write a batch file. The video title is **left out** of it.
2. **Read** (model): for each passage, write claims; for each claim, the script supplies the
   closest existing questions and claims from the search index (Qdrant, new collections
   `catalog_questions` and `catalog_claims`); the model says which question it answers, or
   proposes a new question, and whether it repeats an existing claim. Answers go to a JSON file.
3. **Merge** (script): checks every timestamp against the transcript, writes the notes, re-indexes,
   and prints a "what is new" report: new claims, repeats (added as another source on the existing
   claim), new questions, questions whose status changed.

New questions and dependency links arrive as `state: proposed` and show on one review page.

## What already exists and is reused

| Need | Reuse | Where |
|---|---|---|
| Captions with timestamps, chapters, metadata, shared cache outside git | `yt-transcript.sh`, `clean-transcript.sh`, `yt-metadata.sh` | `~/Workspace/git/youtube/scripts/` (cache: `YT_DATA_DIR`, also used by the social hub) |
| Videos without captions | offline Whisper | plugin skill `note-manager:transcribe-recording` (`whisper-cli` is installed) |
| Note style in Obsidian | `note-manager:write-obsidian-note` and its `rubric.md` | plugin marketplace |
| Video-note shape and "paraphrase, timestamp every point" rules | `video-post-drafter` agent | `social-presence-hub/.claude/agents/` |
| Drawing a PNG from an HTML page | `render-html.mjs` pattern; `ai-native-meanings.html` as the closest card | `social-presence-hub/.claude/skills/minimal-claude-shot/` |
| Numbered-source pages behind one short link | `citation-links` skill | social-presence-hub |
| Launcher entry and port rules | `hub.yaml`, `uv run ~/Workspace/git/hubs/launcher/check.py --repo .` | this repo, `hubs/` |
| Page checks at 1280 and 390 px | `technique-manager:validate-pages`, `development-manager:improve-hub` | plugin marketplace |
| Agent events, session files, tracing | `stream_agent_response` and helpers | `src/knowledge_agents/claude_agent/agent.py` |
| Batch pattern "script prepares, agent answers, script merges" | instagram-manager agents | plugin marketplace |

New code goes in `src/knowledge_agents/catalog/` (note models, vault reading and writing, checker,
rank, dependency graph, export, index), with unit tests on made-up data only. Each skill's scripts
live in `.claude/skills/<skill>/scripts/` and import that package; each `SKILL.md` has the
frontmatter this repo requires and a "Scripts — when to use each" table.

## Phases (each one merges on its own; ordered by value for the effort)

**Phase 0 — make the public repo safe, and settle three tool picks.**
- Checkpoint commit. Then clean the current tree:
  - replace `evals/model_config/datasets/summarization.json` with made-up notes (the "synthetic
    only" rule);
  - stop tracking and ignore `evals/model_config/results/`, `.claude/settings.local.json`,
    `.claude/plans/`, `.claude/memory/`, `vault/private/` (checked-in plans live in
    `docs/plans/`, cleaned for a public repo, like this one);
  - clear the outputs of the four `notebooks/*.ipynb` and remove home paths from them,
    `chat/demo.js`, `docker-compose.yml`, `Makefile` and `DEVELOPMENT.md` (use `$HOME` or an env var);
  - replace the personal email in `pyproject.toml` and `src/__init__.py` with a public contact;
  - move the default Neo4j password out of `claude_agent/graphiti_client.py` into `.env`, and
    refuse to start without it.
- Add `make public-check` for the **whole repo** (pre-commit and CI): fails on `/Users/`, an email
  address, a NotePlan path, a raw transcript, or a quote over the length limit in any tracked file.
  `vault-check` then adds the catalog's own rules on top.
- In parallel, the two-researchers-then-a-checker pass on the picks that are costly to change:
  the site builder (leading: Quartz, which publishes an Obsidian vault with backlinks and a graph),
  the card renderer (leading: an HTML template drawn by a headless browser), and whether naming
  speakers ever needs audio analysis. Picks below are provisional until that lands.
- Docs: `docs/issues/public-repo-private-content.md`, `README.md`.

**Phase 1 — the vault, the note formats and the checker.**
`vault/` with its `.obsidian` settings, the `catalog` package (models, checker, rank, graph),
`make vault-check`, and 10–15 seed questions written with Omar from two or three videos done by
hand, to prove the format before automating it.
Check: `make vault-check` passes; unit tests; open the vault in Obsidian and look at the graph.
Docs: new `docs/CATALOG.md`, `docs/USE_CASES.md`, `CLAUDE.md` commands.

**Phase 2 — skill `ingest-source`** (`/ingest-source <youtube url | noteplan path>`).
Prepare / read / merge as above. Speakers: named from the channel, title, description, chapters
and what is said ("I'm …", a host introducing a guest), each with the timestamp it rests on and a
confidence; a claim is tied to a speaker only when the transcript makes it clear, otherwise marked
unattributed. Qdrant collections and the embedding client are wired here (the agent's
`semantic_search` is switched off today because that client is `None`; `tools.py:66`). If the
embedding model on the Mac Studio is unreachable the skill stops with the command that fixes it.
Logs in the `ev=` shape under `build/logs/ingest.log`.
Check: run on three videos and one allow-listed note; every claim link opens at the right second;
run one video twice and the second run reports zero new claims.

**Phase 3 — skill `organize-questions`.**
Reads the whole question set and proposes: merges of duplicates, splits of too-broad questions,
themes, dependency links with reasons, and the ranked "key questions" page. Writes theme notes
with a generated dependency diagram and reading order. All proposals wait for Omar's accept.
Check: no cycles; the `index.md` ranking shows its reasons; unit tests for rank and ordering.

**Phase 4 — the shared site** (skill `publish-hub`).
Builds the site from `vault/`, question pages first. `private/` is kept out twice: the build
copies only notes marked `visibility: public` into a clean folder and builds from that copy, and a
check on the built output fails if any private id or title appears in it. Adds a public entry to
`hub.yaml` with a free port pair (7138/7139, to be confirmed by the launcher check) and a
GitHub Pages `published` block, matching how the other public hubs here are hosted.
Check: local build viewed at 1280 and 390 px with Chrome DevTools; links to private notes do not
appear. The first publish waits for Omar's OK.
Docs: `docs/ARCHITECTURE.md`, `hub.yaml`.

**Phase 5 — cards** (skill `make-cards`).
One card per claim from its frontmatter: the question, the paraphrased answer, speaker and
channel, the timestamp. Output: a card page on the site (clickable link to the moment in the
video) and a PNG at 1080×1350 / 1200×1200 / 1600×900, the sizes the social hub already uses,
with alt text. PNGs are build output, not committed.
Check: render three cards, read the PNGs, confirm size limits and that no private text appears.

**Phase 6 — one agent, two runners.** (Independent of 1–5 apart from the catalog tools; can run alongside.)
- `claude_agent/tool_server.py`: a stand-alone tool server (stdio) holding the existing tools as
  plain async functions, plus new catalog tools: search questions, read a question with its
  answers, what depends on a question, find similar claims. Fixes the `timezone` NameError in
  `query_knowledge_graph` / `knowledge_changelog` on the way. It is its own process, so it does
  its own start-up (settings from env, Qdrant, Neo4j, the embedding client) by calling
  `init_tool_clients`, and exits with a clear error if one is unreachable.
- `evals/claude_agent/scorer.py` hardcodes an old grader model id; make it a setting defaulting to
  `claude-haiku-5-5`.
- `claude_agent/runners/`: `base.py` (one interface: message in, the current event dicts out),
  `events.py` (one translator from raw stream events, shared by both), `sdk_runner.py` (today's
  `agent.py` logic with `mcp_servers={"notes": {"command", "args", "env"}}`, `tools=[]`,
  `allowed_tools=["mcp__notes__*"]`, dropping `bypassPermissions`), `cli_runner.py` (starts
  `claude -p --output-format stream-json --verbose --include-partial-messages --mcp-config <file>
  --strict-mcp-config --tools "" --allowedTools "mcp__notes__*" --append-system-prompt-file <file>
  --max-turns N [--model M] [--resume <id>]`, reads `system/init` to fail loudly if the tool
  server is not `connected`, maps `system/api_retry` to the existing `rate_limit` event, treats a
  non-zero exit as an error). Not `--bare`, so the existing subscription login keeps working.
- Chosen by `CLAUDE_AGENT_RUNNER=sdk|cli`, a `runner` field on the chat request, and
  `make claude-agent-chat RUNNER=cli`. Session files and tracing move into a wrapper both share.
- Check: unit test feeding the same recorded (made-up) stream to both translators and comparing
  events; `make claude-agent-test`; `make claude-agent-eval RUNNER=sdk` then `RUNNER=cli` and
  compare scores; one chat through the page with each runner.
- Docs: `docs/CLAUDE_AGENT_ARCHITECTURE.md` (its tool table is stale), `docs/TECH_DESIGN.md`,
  `CLAUDE.md` gotchas, the `extend-agent` and `knowledge` skills, pin `claude-agent-sdk`.
- **Status (2026-11-29):** built, documented and traced; 76 unit tests pass. The catalog question
  "What are the open questions about AI agents, and who answers them?" was asked through each
  runner on a laptop: both made the same 4 tool calls in 5 turns and gave the same shape of
  answer (cli 19 s, $0.094; sdk 20 s, $0.123).
- **Catalog eval, scored (2026-11-29, laptop):** a new dataset, `evals/claude_agent/datasets/catalog.json`
  (5 cases: search, read a question, answer-first order, similar claims, two turns), run with
  `make claude-agent-eval-catalog RUNNER=<r> URL=<server>`, since it needs only `vault/`. Every
  runner passed 5 of 5, each picking the expected catalog tool:

  | Runner | Passed | Cost for 5 | Time per case |
  |---|---|---|---|
  | `cli` | 5/5 | $0.21 | 8–20 s |
  | `sdk` | 5/5 | $0.27 | 9–21 s |
  | `inprocess` | 5/5 | $0.37 | similar |

  The first `inprocess` run failed every case in about a second: it still ran the SDK's bundled
  Claude Code 2.1.81, which the API now refuses ("claude_code_version_too_old"). That also broke
  the chat page's default. Fixed by pointing it at the installed `claude`, as the `sdk` runner
  already did (`sdk_runner.use_installed_cli`, with a test). **Waiting:** the full eval on the
  notes and graph datasets, and the chat-page check. Both need the stack on the Mac Studio, which
  is down, so this unpushed branch has to be deployed there first. On these numbers `cli` is the
  cheapest. Switching the default waits on that full eval.

**Phase 7 — feed the social presence hub.**
`make catalog-export` writes one generated file (questions with rank, claims with links, card
paths) and `docs/CATALOG.md` states its shape. The social hub side (reading it, a video kind of
evidence, minting short links for video moments under its own approval rule) is a separate PR in
that repo, following its rules: found through `findRepoDir`, paraphrase only, nothing private.

**Phase 8 — retire the old path** (last, once Phase 6 is proven).
First move the two things that still lean on the proxy: section summaries
(`scripts/seed_sections.py`) and the `neo4j-graph-builder` service call LM Studio directly. Then
remove `agents/`, `guardrails/`, the old routers and `main.py` app, the `agentic-api`, `llm-proxy`
and `test` compose services and their Make targets, and the `agent-compare` skill. Prometheus
**stays** (it also collects the Claude agent's numbers and Grafana reads from it); only its two
`agentic-api` jobs in `config/prometheus.yml` go. Keep Qdrant, Neo4j, tidy-mcp, Langfuse (with its
Postgres), Loki/Grafana, chat. List the tests that go and get Omar's OK before deleting any.
Docs: every living doc named in `CLAUDE.md`, `hub.yaml` ports, `docs/issues/retire-openai-agent-path.md`.

## Verification, end to end

1. `make vault-check` and `make unit-tests` pass.
2. `/ingest-source <a YouTube url>` produces a video note, claims and question updates; open three
   claim links and confirm each lands on the passage that supports it.
3. Ingest a video whose title does not mention a question it answers; confirm it still attaches.
4. `/organize-questions` yields themes, a dependency diagram with no cycles, and a ranked index.
5. Build the site locally; check at both widths; confirm nothing from `vault/private/` is in the output.
6. Ask the agent "what are the open questions about X and who answers them?" with `RUNNER=sdk` and
   `RUNNER=cli`; both use the catalog tools and return the same shape of answer.
7. `uv run ~/Workspace/git/hubs/launcher/check.py --repo .` passes.

## Assumptions made (say so if wrong)

- "Shift to the Anthropic agent SDK" means retiring the older OpenAI-library path; the SDK-based
  agent already here is the base.
- Claims are paraphrased; raw transcripts and raw NotePlan text never enter git.
- "NotePlan should be a source" replaces the earlier "NotePlan is never copied in". What comes out
  of a note is paraphrased claims, held in the git-ignored `vault/private/`, and nothing leaves it
  without Omar's OK for that note.
- Links to videos are plain timestamped YouTube links in the catalog; short links stay the social
  hub's job.
- Naming speakers starts from metadata and the transcript; audio analysis is added only if Phase 0's
  research and real use show it is needed.

## Decisions (Omar, 2026-11-29)

- **Go ahead:** deploy this branch to the Mac Studio, publish the catalog site for the first
  time, and retire the old OpenAI-based path, including deleting its tests (Phase 8).
- **Git history:** scrub the private note text from history, then push. This is done before any
  push, because a scrub afterwards would mean overwriting a public branch.
- **Licence:** GPL v3. `pyproject.toml` now says so, to match `LICENSE`.
- **Speakers:** a channel's name stands in for a speaker only when it is a full personal name,
  the video has one voice, and the speaker introduces themselves by it at the start (Omar,
  2026-12-02; `catalog/speakers.py: channel_speaker`). Before that it never counted. A claim with
  no clear speaker stays unattributed until it is labelled by hand.
- **NotePlan:** no folders are approved for now; `config/noteplan_sources.yaml` stays empty.
