"""The "Waiting for your yes or no" page: every open suggestion and proposed question, with buttons.

It goes only into the local site (`make site-serve`), never the published one: the buttons post a
page comment through the comment server on this Mac, and the watcher hands each answer to Claude.
For a suggestion (`s-…`) Claude runs `make organize-accept` or `make organize-decline`; for a
proposed question or term (`q-…`, `c-…`) Claude sets `state: accepted`, or deletes the note. The
page itself changes nothing.
"""

from __future__ import annotations

import html
from typing import Any

from knowledge_agents.catalog import suggestions
from knowledge_agents.catalog.generate import END, START
from knowledge_agents.catalog.vault import Vault

PAGE = "decide.html"  # served at /decide; no folder may share the name (CLAUDE.md gotcha 23)


def _label(vault: Vault, note_id: str) -> str:
    note = vault.notes.get(note_id)
    if note is None:
        return note_id
    return str(note.meta.get("question") or note.meta.get("title") or note.meta.get("name") or note_id)


def _text(value: Any) -> str:
    return " ".join(str(value or "").split())


def suggestion_item(vault: Vault, s: dict[str, Any]) -> dict[str, str]:
    """What the page shows for one open suggestion, in plain words."""
    kind, sid = s["kind"], s["id"]
    q = _label(vault, s.get("question", ""))
    if kind == "new-question":
        return {"id": f"suggestion-{sid}", "ref": sid, "title": "Add a new question",
                "what": _text(s["text"]), "why": _text(s.get("blurb") or s.get("why")),
                "yes": f"Adds it to the theme “{_label(vault, s['theme'])}” as a proposed question, on the "
                       "site from the next publish. It then comes back to this page for its own yes.",
                "no": "Recorded as a no, so the organizer never suggests it again."}
    if kind == "depends-on":
        return {"id": f"suggestion-{sid}", "ref": sid, "title": "Answer one question before another",
                "what": f"Answer “{_label(vault, s['on'])}” before “{q}”.", "why": _text(s["reason"]),
                "yes": f"On “{q}”, adds “{_label(vault, s['on'])}” under “Answer these first”; "
                       "the reading order and ranks are worked out again.",
                "no": "Recorded as a no, so the organizer never suggests this link again."}
    if kind == "theme":
        old = vault.notes[s["question"]].meta.get("theme") if s["question"] in vault.notes else ""
        return {"id": f"suggestion-{sid}", "ref": sid, "title": "Move a question to another theme",
                "what": f"Move “{q}” to “{_label(vault, s['theme'])}”.", "why": _text(s["reason"]),
                "yes": f"Moves it from “{_label(vault, old)}” to “{_label(vault, s['theme'])}”.",
                "no": "Recorded as a no, so the organizer never suggests this move again."}
    if kind == "merge":
        others = ", ".join(f"“{_label(vault, x)}”" for x in s["questions"] if x != s["into"])
        return {"id": f"suggestion-{sid}", "ref": sid, "title": "Merge questions",
                "what": f"Merge {others} into “{_label(vault, s['into'])}”.", "why": _text(s["reason"]),
                "yes": "Claude merges them by hand (answers and links move to the one kept), then records your yes.",
                "no": "Recorded as a no, so the organizer never suggests this merge again."}
    parts = "; ".join(_text(p) for p in s.get("into") or [])
    return {"id": f"suggestion-{sid}", "ref": sid, "title": "Split a question",
            "what": f"Split “{q}” into: {parts}.", "why": _text(s["reason"]),
            "yes": "Claude splits it by hand and moves each answer to the part it answers, then records your yes.",
            "no": "Recorded as a no, so the organizer never suggests this split again."}


def _first_paragraph(body: str) -> str:
    """The first written paragraph, skipping headings and the generated block (its links are not a reason)."""
    if START in body and END in body:
        body = body[: body.index(START)] + body[body.index(END) + len(END):]
    return next((p.strip() for p in body.split("\n\n") if p.strip() and not p.lstrip().startswith(("#", "<!--"))), "")


def proposed_item(vault: Vault, note) -> dict[str, str]:
    first = str(note.meta.get("definition") or "") if note.kind == "concept" else ""
    first = first or _first_paragraph(note.body)
    if note.kind == "question":
        return {"id": f"question-{note.id}", "ref": note.id, "title": "Keep this question",
                "what": _label(vault, note.id), "why": _text(first),
                "yes": "Claude sets it to accepted: it stays on the site, no longer marked as proposed.",
                "no": "Claude deletes the question (git keeps the old copy); it leaves the site at the next publish."}
    return {"id": f"concept-{note.id}", "ref": note.id, "title": "Put this term in the glossary",
            "what": _label(vault, note.id), "why": _text(first),
            "yes": "Claude sets it to accepted: it marks the notes that name it, and joins the glossary and "
                   "the site at the next publish.",
            "no": "Claude deletes the term (git keeps the old copy)."}


def items(vault: Vault) -> list[dict[str, str]]:
    open_rows = [s for s in suggestions.rows(vault)
                 if s.get("decision", "open") == "open" and s.get("kind") in suggestions.KINDS]
    out = [suggestion_item(vault, s) for s in open_rows]
    for note in vault.notes.values():
        if note.kind in ("question", "concept") and note.meta.get("state") == "proposed" \
                and note.public and not note.in_private_dir:
            out.append(proposed_item(vault, note))
    return out


def _card(item: dict[str, str]) -> str:
    e = html.escape
    return f"""<article class="card" data-comment-id="{e(item['id'])}" data-ref="{e(item['ref'])}" data-title="{e(item['title'])}">
  <p class="kind">{e(item['title'])} <span class="ref">{e(item['ref'])}</span></p>
  <h2>{e(item['what'])}</h2>
  {f'<p class="why"><b>Why:</b> {e(item["why"])}</p>' if item['why'] else ''}
  <dl>
    <dt>If you say yes</dt><dd>{e(item['yes'])}</dd>
    <dt>If you say no</dt><dd>{e(item['no'])}</dd>
  </dl>
  <textarea placeholder="A note for Claude (optional)" rows="2"></textarea>
  <div class="buttons"><button class="yes" data-answer="yes">Yes</button><button class="no" data-answer="no">No</button></div>
  <p class="status" aria-live="polite"></p>
</article>"""


STYLE = """
:root { --bg:#faf8f5; --fg:#1f1d1a; --muted:#6b665e; --card:#fff; --line:#e3ded6; --yes:#1f7a4d; --no:#a33a2c; }
@media (prefers-color-scheme: dark) { :root { --bg:#161513; --fg:#ece8e1; --muted:#a39d93; --card:#201e1b; --line:#38342e; --yes:#4fbf86; --no:#e0705f; } }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font:16px/1.5 -apple-system, "Segoe UI", sans-serif; }
main { max-width:760px; margin:0 auto; padding:32px 16px 180px; }  /* room for the comment bar */
a { color:inherit; }
h1 { font-size:1.7rem; margin:0 0 8px; }
.lead, .kind, .ref, .status, dt { color:var(--muted); }
.banner { border:1px solid var(--no); border-radius:8px; padding:10px 14px; margin:16px 0; display:none; }
.card { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:18px 20px; margin:16px 0; }
.card.done { opacity:.65; }
.kind { margin:0; font-size:.85rem; text-transform:uppercase; letter-spacing:.04em; }
.ref { text-transform:none; font-family:ui-monospace, monospace; margin-left:6px; }
h2 { font-size:1.15rem; margin:6px 0 8px; }
dl { margin:8px 0; } dt { font-size:.85rem; margin-top:6px; } dd { margin:0; }
textarea { width:100%; margin-top:10px; padding:8px; border:1px solid var(--line); border-radius:8px; background:var(--bg); color:var(--fg); font:inherit; }
.buttons { display:flex; gap:10px; margin-top:10px; }
button { flex:0 0 auto; min-width:96px; padding:9px 18px; border-radius:8px; border:0; color:#fff; font:inherit; font-weight:600; cursor:pointer; }
button.yes { background:var(--yes); } button.no { background:var(--no); }
button:disabled { opacity:.4; cursor:default; }
.status { margin:8px 0 0; font-size:.9rem; }
"""

SCRIPT = """
// The comment server adds its own script tag after this one, so wait for the page to load.
addEventListener('DOMContentLoaded', () => {
  const client = document.querySelector('script[src*="/__page-comments/client.js"]');
  const token = client && client.dataset.token;
  const cards = [...document.querySelectorAll('.card')];
  if (!token) {
    document.querySelector('.banner').style.display = 'block';
    cards.forEach(c => c.querySelectorAll('button').forEach(b => b.disabled = true));
    return;
  }
  const headers = { 'content-type': 'application/json', 'x-page-comments-token': token };
  const show = (card, text) => { card.querySelector('.status').textContent = text; };
  // Only "Yes to <ref>" or "No to <ref>" counts as an answer; any other comment on a card is not.
  const answerIn = (card, body) => {
    const m = /^(Yes|No) to (\\S+):/.exec(body || '');
    return m && m[2] === card.dataset.ref ? m[1].toLowerCase() : null;
  };
  const answered = (card, thread) => {
    const last = thread.messages[thread.messages.length - 1];
    const said = answerIn(card, thread.messages[0].body);
    // Claude's reply on a still-open answer means it could not be made as asked: let Omar answer again.
    const reopened = last.author === 'claude';
    card.classList.toggle('done', !reopened);
    card.querySelectorAll('button').forEach(b => b.disabled = !reopened);
    show(card, reopened ? `You said ${said}. Claude: ${last.body} You can answer again.`
                        : `You said ${said}. Waiting for Claude to make it.`);
  };
  // Until the earlier answers load, no button may be pressed: a card may already have one.
  cards.forEach(c => c.querySelectorAll('button').forEach(b => b.disabled = true));
  fetch('/__page-comments/threads?page=' + encodeURIComponent(location.pathname), { headers })
    .then(r => { if (!r.ok) throw new Error(`the comment server answered ${r.status}`); return r.json(); })
    .then(data => {
      cards.forEach(c => c.querySelectorAll('button').forEach(b => b.disabled = false));
      for (const t of data.threads || []) {
        const card = cards.find(c => c.dataset.commentId === (t.anchor && t.anchor.commentId));
        if (card && !t.resolved && answerIn(card, t.messages[0] && t.messages[0].body)) answered(card, t);
      }
    }).catch(err => {
      const banner = document.querySelector('.banner');
      banner.textContent = `Could not load the answers you already gave (${err.message}), so the buttons are off. Reload the page.`;
      banner.style.display = 'block';
      console.error('decide: loading threads failed', err);
    });
  cards.forEach(card => card.querySelectorAll('button').forEach(button => {
    button.addEventListener('click', async () => {
      const answer = button.dataset.answer, ref = card.dataset.ref;
      const note = card.querySelector('textarea').value.trim();
      const body = `${answer === 'yes' ? 'Yes' : 'No'} to ${ref}: ${card.querySelector('h2').textContent}`
                   + (note ? `\\n\\n${note}` : '');
      card.querySelectorAll('button').forEach(b => b.disabled = true);
      show(card, 'Sending…');
      const res = await fetch('/__page-comments/threads', { method: 'POST', headers, body: JSON.stringify({
        anchor: { type: 'element', commentId: card.dataset.commentId,
                  css: `[data-comment-id="${card.dataset.commentId}"]`, tag: 'article', label: card.dataset.title },
        page: { url: location.href, path: location.pathname, title: document.title },
        viewport: { w: innerWidth, h: innerHeight, dpr: devicePixelRatio },
        body }) }).catch(() => null);
      if (res && res.status === 201) answered(card, { messages: [{ author: 'you', body }] });
      else { show(card, `Not sent (${res ? res.status : 'no answer from the comment server'}). Try again.`);
             card.querySelectorAll('button').forEach(b => b.disabled = false); }
    });
  }));
});
"""


def page_html(vault: Vault) -> str:
    waiting = items(vault)
    body = "\n".join(_card(i) for i in waiting) if waiting else "<p>Nothing is waiting for you.</p>"
    count = f"{len(waiting)} waiting" if waiting else "nothing waiting"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Waiting for your yes or no</title><style>{STYLE}</style></head>
<body><main>
<p><a href="/">← The AI questions catalog</a></p>
<h1>Waiting for your yes or no</h1>
<p class="lead">Suggestions for the questions, and new questions, {count}. Each button leaves a comment that
Claude picks up and makes; nothing changes until then. A no to a suggestion is kept, so it is not suggested again.</p>
<p class="banner">The buttons only work on this Mac, through the comment server: run <code>make site-serve</code>
and open <a href="http://127.0.0.1:7140/decide">127.0.0.1:7140/decide</a>.</p>
{body}
</main>
<script>{SCRIPT}</script>
</body></html>
"""
