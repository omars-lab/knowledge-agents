"""Name who is speaking in a video, then give its claims their speakers.

    python .claude/skills/ingest-source/scripts/name_speakers.py --prepare <url or id> [...]
    python .claude/skills/ingest-source/scripts/name_speakers.py --merge <url or id> [...] [--dry-run]

--prepare writes BATCHES/<id>.speakers.json: the video's written details (title, channel,
description, chapters, from yt-dlp, cached), its turns from the caption track's speaker-change
marks (number, times, words) and the speakers already in the vault. It is a separate batch from
the claims batch on purpose: the claim reader never sees the title.

--merge reads the speaker-namer agent's BATCHES/<id>.speakers.answers.json and checks it
(knowledge_agents.catalog.speakers): a name must be spelled in the written details, or be the
channel's name within the limits of speakers.channel_speaker (a full personal name, one voice, and
the speaker introducing themselves by it); a same_as must point at a listed speaker. Then it writes new vault/speakers/sp-<name>.md notes, saves the speaker
spans on the video note, and re-runs the claim merge so each claim's speaker is worked out from
them. The description never enters the vault.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import fetch_captions as fc  # noqa: E402  (same folder; it also puts src/ on the path)
import merge_claims as mc  # noqa: E402
import prepare_batch as pb  # noqa: E402

from knowledge_agents.catalog import claims as cl  # noqa: E402
from knowledge_agents.catalog import speakers as spk  # noqa: E402
from knowledge_agents.catalog.captions import CaptionFormatError, turns, words_from_json3  # noqa: E402
from knowledge_agents.catalog.vault import load_vault  # noqa: E402


def batch_path(vid: str) -> Path:
    return pb.BATCHES / f"{vid}.speakers.json"


def prepare(target: str) -> bool:
    try:
        vid = fc.video_id(target)
        path, end_ms = fc.fetch(vid, refresh=False)
        words = words_from_json3(json.loads(path.read_text(encoding="utf-8")))
        details = fc.info(vid)
    except (fc.FetchError, CaptionFormatError, json.JSONDecodeError) as exc:
        fc.log("error", target=target, msg=str(exc))
        return False
    vault = load_vault(mc.VAULT)
    known = [{"id": n.id, "name": n.meta.get("name")} for n in vault.of_kind("speaker", public_only=True)]
    rows = [{"n": i, "start_seconds": round(t.start_seconds, 1), "end_seconds": round(t.end_seconds, 1),
             "text": t.text} for i, t in enumerate(turns(words, end_ms), start=1)]
    if len(rows) == 1:
        fc.log("speaker_marks_none", video=vid,
               msg="no speaker-change marks; only a one-voice video can be named (docs/issues/caption-speaker-marks-missing.md)")
    out = batch_path(vid)
    pb.BATCHES.mkdir(parents=True, exist_ok=True)
    stale = pb.BATCHES / f"{vid}.speakers.answers.json"
    if stale.exists():  # the agent may not read it, so its Write can't overwrite it; a rerun starts clean
        stale.unlink()
        fc.log("speaker_answers_removed", video=vid, path=stale, msg="earlier answers removed for a fresh read")
    out.write_text(json.dumps({"video": vid, "details": details, "known_speakers": known, "turns": rows,
                               "answers_file": str(pb.BATCHES / f"{vid}.speakers.answers.json")}, indent=1),
                   encoding="utf-8")
    fc.log("speaker_batch", video=vid, turns=len(rows), known_speakers=len(known), path=out)
    return True


def merge(target: str, dry_run: bool) -> bool:
    try:
        vid = fc.video_id(target)
        answers_path = pb.BATCHES / f"{vid}.speakers.answers.json"
        for p, fix in ((batch_path(vid), f"run name_speakers.py --prepare {vid}"),
                       (answers_path, "run the speaker-namer agent on the speaker batch")):
            if not p.exists():
                raise fc.FetchError(f"{p} is missing; {fix}")
        batch, answers = json.loads(batch_path(vid).read_text()), json.loads(answers_path.read_text())
        words = None
        if any(cut in t for t in answers.get("turns") or [] for cut in spk.CUTS):
            path, _ = fc.fetch(vid, refresh=False)  # cached; only needed to place from_words/until_words
            words = words_from_json3(json.loads(path.read_text(encoding="utf-8")))
        named = spk.check(batch, answers, words)
        title, channel, published = mc.metadata(vid)
    except (fc.FetchError, json.JSONDecodeError, KeyError, ValueError) as exc:
        fc.log("error", target=target, msg=str(exc))
        return False
    for why in named.refused:
        fc.log("speaker_refused", video=vid, msg=why)
    span_seconds = sum(s["end_seconds"] - s["start_seconds"] for s in named.spans)
    fc.log("speakers", video=vid, speakers=",".join(named.speakers) or "none",
           new=sum(1 for s in named.speakers.values() if s["new"]), refused=len(named.refused),
           spans=len(named.spans), named_seconds=span_seconds, dry_run=dry_run)
    if dry_run:
        return True
    (mc.VAULT / "speakers").mkdir(exist_ok=True)
    for sid, s in named.speakers.items():
        note = mc.VAULT / "speakers" / f"{sid}.md"
        if s["new"] and not note.exists():
            note.write_text(spk.speaker_note(sid, s["name"], s["role"]), encoding="utf-8")
    video = mc.VAULT / "sources" / "videos" / f"{cl.video_id_note(vid)}.md"
    video.parent.mkdir(parents=True, exist_ok=True)
    video.write_text(cl.video_note(vid, title, channel, published, named.spans), encoding="utf-8")
    if (pb.BATCHES / f"{vid}.answers.json").exists():
        return mc.merge(vid, dry_run=False)  # rewrites the claims with speakers worked out from the spans
    fc.log("speakers_saved", video=vid, msg="no claims answers yet; claims get speakers at their merge")
    return True


def main() -> int:
    argv = sys.argv[1:]
    dry, do_prepare, do_merge = "--dry-run" in argv, "--prepare" in argv, "--merge" in argv
    if do_prepare == do_merge:
        fc.log("error", msg="pass exactly one of --prepare or --merge")
        return 2
    args = fc.parse([a for a in argv if a not in ("--dry-run", "--prepare", "--merge")])
    ok = [prepare(t) if do_prepare else merge(t, dry) for t in args.targets]
    fc.log("done", videos=len(ok), failed=ok.count(False))
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
