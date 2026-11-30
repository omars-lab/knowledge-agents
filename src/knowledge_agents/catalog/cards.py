"""One shareable card per public claim: the question, the paraphrased answer, who said it, and the
moment in the video. Built from public notes only; the HTML is drawn into a PNG by a headless
browser (see .claude/skills/make-cards/scripts/cards.py).
"""

from __future__ import annotations

import html
from dataclasses import dataclass

from knowledge_agents.catalog.derive import claim_answers
from knowledge_agents.catalog.vault import Note, Vault

# The sizes the social hub already posts at: portrait, square, landscape.
SIZES = ((1080, 1350), (1200, 1200), (1600, 900))
# The same words the question pages group answers under.
STANCE_LABEL = {"agrees": "Agrees", "disagrees": "Disagrees", "nuance": "Adds nuance"}
# Where the site keeps the PNGs. Not "cards": Quartz would make a cards/ folder next to
# cards.html, and the server then sends /cards to the empty folder instead of the page.
PICTURES_DIR = "card-pictures"
STANCE_COLOUR = {"agrees": "#1f7a4d", "disagrees": "#b23a2e", "nuance": "#8a5a00"}


class CardError(Exception):
    """A claim that cannot become a card; the message says why."""


@dataclass
class Card:
    id: str
    question: str
    question_id: str
    stance: str
    statement: str
    speaker: str  # a name, or "" when nobody is named
    speaker_role: str
    channel: str
    video_title: str
    at_seconds: int | None
    link: str  # the moment in the video, or "" for a claim with no video

    @property
    def clock(self) -> str:
        s = self.at_seconds or 0
        return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"

    @property
    def alt(self) -> str:
        who = self.speaker or "An unnamed speaker"
        where = f" on {self.channel}" if self.channel else ""
        when = f" At {self.clock} in “{self.video_title}”." if self.link else ""
        return (f"Card. Question: {self.question} {who}{where} "
                f"{STANCE_LABEL.get(self.stance, 'answers').lower()}: {self.statement}{when}")


def _public(vault: Vault, nid: str) -> Note | None:
    note = vault.notes.get(str(nid))
    return note if note is not None and note.public and not note.in_private_dir else None


def card_for(vault: Vault, claim: Note) -> Card:
    """The card's facts, from public notes only. Raises CardError when the claim is private or
    answers no public question."""
    if claim.kind != "claim" or not claim.public or claim.in_private_dir:
        raise CardError(f"{claim.id} is not a public claim")
    answer = next(((q, s) for q, s in claim_answers(claim.meta) if _public(vault, q)), None)
    if answer is None:
        raise CardError(f"{claim.id} answers no public question")
    question = _public(vault, answer[0])
    speaker = _public(vault, claim.meta.get("speaker", ""))
    source = _public(vault, claim.meta.get("source", ""))
    if claim.meta.get("source") and source is None:
        raise CardError(f"{claim.id}'s source {claim.meta.get('source')} is not public")
    role = ""
    if speaker is not None:
        role = next((ln.strip() for ln in speaker.body.split("\n") if ln.strip() and not ln.startswith("#")), "")
        role = role[:1].upper() + role[1:]
    start = claim.meta.get("start_seconds")
    return Card(
        id=claim.id, question=str(question.meta.get("question", "")), question_id=question.id,
        stance=answer[1], statement=str(claim.meta.get("statement", "")).strip(),
        speaker=str(speaker.meta.get("name", "")) if speaker else "", speaker_role=role,
        channel=str(source.meta.get("channel", "")) if source else "",
        video_title=str(source.meta.get("title", "")) if source else "",
        at_seconds=int(start) if isinstance(start, int) else None,
        link=str(claim.meta.get("link", "")),
    )


def cards(vault: Vault) -> tuple[list[Card], list[str]]:
    """Every card the vault can make, and why each other public claim made none."""
    out, skipped = [], []
    for claim in vault.of_kind("claim", public_only=True):
        try:
            out.append(card_for(vault, claim))
        except CardError as exc:
            skipped.append(str(exc))
    return out, skipped


def _short_link(link: str) -> str:
    return link.removeprefix("https://").removeprefix("www.")


# Shrinks the answer, then the question, until the card fits; then marks the body
# data-fit="ok", or "overflow" when even the smallest size spills over.
FIT_SCRIPT = """
(function () {
  var card = document.querySelector('.card');
  function fits() { return card.scrollHeight <= card.clientHeight + 1; }
  ['.answer', '.question'].forEach(function (sel) {
    var el = document.querySelector(sel);
    var size = parseFloat(getComputedStyle(el).fontSize), floor = size * 0.6;
    while (!fits() && size > floor) { size -= 1; el.style.fontSize = size + 'px'; }
  });
  document.body.dataset.fit = fits() ? 'ok' : 'overflow';
})();
"""


def card_html(card: Card, width: int, height: int) -> str:
    """A self-contained page exactly width x height. All text is escaped."""
    e = html.escape
    u = min(width, height) / 100  # one unit: 1% of the short side
    colour = STANCE_COLOUR.get(card.stance, "#444")
    who = e(card.speaker) if card.speaker else "Speaker not named"
    role = f'<div class="role">{e(card.speaker_role)}</div>' if card.speaker_role else ""
    where = e(card.channel) if card.channel else ""
    moment = (f'<div class="moment">At {card.clock} in “{e(card.video_title)}”</div>'
              f'<div class="link">{e(_short_link(card.link))}</div>') if card.link else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{e(card.id)}</title>
<style>
html, body {{ margin: 0; width: {width}px; height: {height}px; background: #f7f3ec; }}
.card {{ box-sizing: border-box; width: {width}px; height: {height}px; overflow: hidden;
  padding: {6 * u:.0f}px {7 * u:.0f}px; display: flex; flex-direction: column; gap: {3 * u:.0f}px;
  border-top: {1.4 * u:.0f}px solid {colour};
  font-family: -apple-system, "Helvetica Neue", Helvetica, Arial, sans-serif; color: #1d1b18; }}
.kicker {{ font-size: {2.2 * u:.0f}px; letter-spacing: .12em; text-transform: uppercase; color: #6b645a; }}
.question {{ font-size: {4.6 * u:.0f}px; line-height: 1.18; font-weight: 650; margin: 0; }}
.stance {{ align-self: flex-start; font-size: {2.4 * u:.0f}px; font-weight: 600; color: #fff;
  background: {colour}; border-radius: {1 * u:.0f}px; padding: {.6 * u:.0f}px {1.6 * u:.0f}px; }}
.answer {{ flex: 1; font-size: {5.4 * u:.0f}px; line-height: 1.25; margin: 0; font-weight: 450; }}
.footer {{ border-top: 2px solid #d9d1c4; padding-top: {2.4 * u:.0f}px; font-size: {2.5 * u:.0f}px;
  line-height: 1.35; color: #3a362f; }}
.who {{ font-weight: 650; color: #1d1b18; }}
.role, .moment {{ color: #6b645a; }}
.link {{ font-family: ui-monospace, Menlo, monospace; font-size: {2.1 * u:.0f}px; color: {colour}; }}
</style></head>
<body><div class="card">
<div class="kicker">A question the AI field is asking</div>
<h1 class="question">{e(card.question)}</h1>
<div class="stance">{e(STANCE_LABEL.get(card.stance, "Answers"))}</div>
<p class="answer">{e(card.statement)}</p>
<div class="footer"><div><span class="who">{who}</span>{" · " + where if where else ""}</div>{role}{moment}</div>
</div>
<script>{FIT_SCRIPT}</script>
</body></html>
"""


def gallery_markdown(entries: list[dict]) -> str:
    """The site's cards page: each card's square picture with its alt text, the claim's page and
    the moment in the video. `entries` are manifest rows (id, question_id, alt, link, files)."""
    lines = ["---", "title: Cards", "---", "",
             "One card per answer in the catalog, sized to share. Each links back to the moment "
             "in the video it comes from.", ""]
    for row in entries:
        square = row["files"].get("1200x1200")
        if not square:
            continue
        alt = row["alt"].replace("[", "(").replace("]", ")").replace("\n", " ")
        lines += [f"## [[{row['id']}]]", "", f"![{alt}]({PICTURES_DIR}/{row['id']}/{square})", "",
                  f"Answers [[{row['question_id']}]]."
                  + (f" [Watch the moment]({row['link']})." if row.get("link") else ""), ""]
    return "\n".join(lines)
