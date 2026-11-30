"""Check the claims the model wrote for one video and write them into the vault.

    python .claude/skills/ingest-source/scripts/merge_claims.py <url or id> [--dry-run]

Reads BATCHES/<id>.json (from prepare_batch.py) and BATCHES/<id>.answers.json (from the
claim-reader agent). Every claim is checked against the batch (knowledge_agents.catalog.claims):
a real passage, a time inside it, a public question it was offered, and a paraphrase rather than
copied words. Refused claims are logged with the reason and left out.

Then it writes vault/sources/videos/v-<id>.md (title, channel and date from yt-dlp, cached next to
the captions) and vault/claims/v-<id>-NN.md, replacing this video's earlier claims, rebuilds the
generated sections and runs the vault check. New questions the model proposed are not written as
notes: they go to BATCHES/<id>.new-questions.json and the log, for Omar to accept or not.
Speaker spans saved on the video note by name_speakers.py are kept, and each claim's speaker is
worked out from them.

Prints a what-is-new report as `ev=` lines.
"""

from __future__ import annotations

import json
import sys
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_captions as fc  # noqa: E402  (same folder; it also puts src/ on the path)
import prepare_batch as pb  # noqa: E402

from knowledge_agents.catalog import claims as cl  # noqa: E402
from knowledge_agents.catalog import generate  # noqa: E402
from knowledge_agents.catalog.check import check_vault  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402

VAULT = fc.REPO / "vault"


def metadata(vid: str) -> tuple[str, str, date]:
    """Title, channel and upload date (fetch_captions.info, cached next to the captions)."""
    m = fc.info(vid)
    return m["title"], m["channel"], datetime.strptime(m["upload_date"], "%Y%m%d").date()


def saved_spans(vid: str) -> list[dict]:
    """The speaker spans name_speakers.py saved on the video note, so a re-merge keeps them."""
    path = VAULT / "sources" / "videos" / f"{cl.video_id_note(vid)}.md"
    if not path.exists():
        return []
    note = load_vault(VAULT).notes.get(cl.video_id_note(vid))
    return list((note.meta.get("speaker_spans") if note else None) or [])


def merge(target: str, dry_run: bool) -> bool:
    try:
        vid = fc.video_id(target)
        batch_path = pb.BATCHES / f"{vid}.json"
        answers_path = pb.BATCHES / f"{vid}.answers.json"
        for p, fix in ((batch_path, f"make batch-prepare URL={vid}"),
                       (answers_path, "run the claim-reader agent on the batch file")):
            if not p.exists():
                raise fc.FetchError(f"{p} is missing; {fix}")
        batch, answers = json.loads(batch_path.read_text()), json.loads(answers_path.read_text())
        vault = load_vault(VAULT)
        public_q = {n.id for n in vault.of_kind("question", public_only=True)}
        got = cl.check(batch, answers, public_q)
        for i, why in got.refused:
            fc.log("claim_refused", video=vid, claim=i, msg=why)
        for i, what in got.trimmed:
            fc.log("claim_time_trimmed", video=vid, claim=i, msg=what)
        title, channel, published = metadata(vid)
    except (fc.FetchError, json.JSONDecodeError, KeyError, ValueError) as exc:
        fc.log("error", target=target, msg=str(exc))
        return False

    src = cl.video_id_note(vid)
    old = sorted((VAULT / "claims").glob(f"{src}-*.md"))
    spans = saved_spans(vid)
    notes = cl.claim_notes(vid, batch, got.claims, date.today(), spans)
    questions = sorted({a["question"] for c in got.claims for a in c["answers"]})
    repeats = [c for c in got.claims if c.get("same_as")]
    for c in repeats:
        fc.log("repeat", video=vid, passage=c["passage"], same_as=c["same_as"])
    earlier = [n.meta for n in vault.of_kind("claim") if n.meta.get("source") == src]
    again = [c for c in got.claims if not c.get("same_as") and cl.seen_before(c, earlier)]
    fc.log("merge", video=vid, claims=len(notes), new_claims=len(notes) - len(repeats) - len(again),
           already_had=len(again), repeats=len(repeats), refused=len(got.refused), trimmed=len(got.trimmed), replaced=len(old),
           new_questions=len(got.new_questions), questions=",".join(questions) or "none",
           dry_run=dry_run)
    if dry_run:
        return True

    for p in old:
        p.unlink()
    (VAULT / "claims").mkdir(exist_ok=True)
    (VAULT / "sources" / "videos").mkdir(parents=True, exist_ok=True)
    (VAULT / "sources" / "videos" / f"{src}.md").write_text(cl.video_note(vid, title, channel, published, spans), encoding="utf-8")
    for cid, text in notes.items():
        (VAULT / "claims" / f"{cid}.md").write_text(text, encoding="utf-8")
    (pb.BATCHES / f"{vid}.new-questions.json").write_text(json.dumps(got.new_questions, indent=1))
    for q in got.new_questions:
        fc.log("new_question", video=vid, passage=q["passage"], question=q["question"])

    generate.write(load_vault(VAULT))
    report = check_vault(load_vault(VAULT))
    for p in report.problems:
        fc.log("vault_problem", msg=str(p))
    fc.log("merged", video=vid, claims=len(notes), vault_problems=len(report.problems))
    return not report.problems


def main() -> int:
    argv = sys.argv[1:]
    dry = "--dry-run" in argv
    args = fc.parse([a for a in argv if a != "--dry-run"])
    ok = [merge(t, dry) for t in args.targets]
    fc.log("done", videos=len(ok), failed=ok.count(False))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
