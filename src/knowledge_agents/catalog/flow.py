"""The "how the questions connect" view: one row per question, drawn like a small sankey.

Left: the questions it helps answer (they depend on it). Middle: the question. Right: the
questions that need answering first (it depends on them). Rows are sorted by how many questions
depend on it directly, then by how many depend on it in all (through other questions), then by id.

Pure functions over plain data, so the site build decides which questions go in (public only).
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
from typing import Mapping, Sequence

from knowledge_agents.catalog import graph

BOX_H = 76  # height of one question box, px (four lines of text)
MIN_ROW_H = 110  # a row is at least this tall, so the middle question and its counts fit
GAP = 10  # space between boxes in a column, px
BAND_W = 120  # width of the band drawings between columns, px (stretched by CSS)


@dataclass(frozen=True)
class Row:
    id: str
    helps: list[str]  # questions that depend on this one (left)
    needs: list[str]  # questions this one depends on (right)
    downstream: int  # every question that depends on it, directly or through others


def all_downstream(qid: str, rev: Mapping[str, Sequence[str]]) -> set[str]:
    seen: set[str] = set()
    todo = list(rev.get(qid, ()))
    while todo:
        n = todo.pop()
        if n not in seen and n != qid:
            seen.add(n)
            todo.extend(rev.get(n, ()))
    return seen


def flow_rows(edges: Mapping[str, Sequence[str]]) -> list[Row]:
    """`edges` maps each question to the questions it depends on. Targets outside `edges` are
    dropped, so a caller that passes public questions only never shows a private one."""
    known = {q: [d for d in deps if d in edges] for q, deps in edges.items()}
    rev = graph.dependents(known)
    rows = [Row(q, rev.get(q, []), sorted(known[q]), len(all_downstream(q, rev))) for q in known]
    return sorted(rows, key=lambda r: (-len(r.helps), -r.downstream, r.id))


def column_height(n: int) -> int:
    return max(1, n) * BOX_H + (max(1, n) - 1) * GAP


def bands(n: int, height: int, side: str) -> str:
    """SVG of n bands joining a column of n boxes to the middle box, which spans the full height.
    `side` is "left" (boxes on the left edge) or "right"."""
    if n == 0:
        return ""
    col_top = (height - column_height(n)) / 2
    slice_h = height / n
    paths = []
    for i in range(n):
        y0 = col_top + i * (BOX_H + GAP)
        y1 = y0 + BOX_H
        m0, m1 = i * slice_h, (i + 1) * slice_h
        a, b = (0, BAND_W) if side == "left" else (BAND_W, 0)  # a: the box side, b: the middle
        (ya0, ya1), (yb0, yb1) = (y0, y1), (m0, m1)
        mid = BAND_W / 2
        paths.append(
            f'<path d="M{a},{ya0:.1f} C{mid},{ya0:.1f} {mid},{yb0:.1f} {b},{yb0:.1f} '
            f'L{b},{yb1:.1f} C{mid},{yb1:.1f} {mid},{ya1:.1f} {a},{ya1:.1f} Z"/>'
        )
    return (f'<svg class="qf-bands" viewBox="0 0 {BAND_W} {height}" preserveAspectRatio="none" '
            f'height="{height}" aria-hidden="true">' + "".join(paths) + "</svg>")


def box(qid: str, labels: Mapping[str, str], href_prefix: str, comment_id: str, cls: str = "") -> str:
    """One question box. `comment_id` gives page comments a stable anchor on this exact box."""
    label = escape(labels.get(qid, qid))
    return (f'<a class="qf-box {cls}" href="{href_prefix}{escape(qid)}" title="{escape(qid)}" '
            f'data-comment-id="{escape(comment_id)}">{label}</a>')


def column(ids: Sequence[str], labels, href_prefix, height: int, empty: str, heading: str, prefix: str) -> str:
    inner = "".join(box(q, labels, href_prefix, f"{prefix}-{q}") for q in ids) or f'<span class="qf-empty">{empty}</span>'
    return (f'<div class="qf-col" style="min-height:{height}px">'
            f'<span class="qf-mobile-label">{heading}</span>{inner}</div>')


def row_html(row: Row, labels: Mapping[str, str], href_prefix: str) -> str:
    height = max(column_height(len(row.helps)), column_height(len(row.needs)), MIN_ROW_H)
    more = row.downstream - len(row.helps)
    count = f"helps answer {len(row.helps)}" + (f" ({row.downstream} counting further on)" if more else "")
    middle = (f'<div class="qf-mid" style="height:{height}px">'
              f'<a class="qf-box qf-focus" href="{href_prefix}{escape(row.id)}" title="{escape(row.id)}" '
              f'data-comment-id="flow-{escape(row.id)}">'
              f"<span>{escape(labels.get(row.id, row.id))}</span>"
              f'<span class="qf-count">{count} · needs {len(row.needs)} first</span></a></div>')
    return (
        f'<section class="qf-row" id="{escape(row.id)}" data-comment-id="flow-row-{escape(row.id)}">'
        + column(row.helps, labels, href_prefix, height, "Nothing depends on it yet", "Helps answer",
                 f"flow-{row.id}-helps")
        + f'<div class="qf-band">{bands(len(row.helps), height, "left")}</div>'
        + middle
        + f'<div class="qf-band">{bands(len(row.needs), height, "right")}</div>'
        + column(row.needs, labels, href_prefix, height, "Nothing to answer first", "Answer these first",
                 f"flow-{row.id}-needs")
        + "</section>"
    )


STYLE = """<style>
.qf-head,.qf-row{display:grid;grid-template-columns:minmax(0,1fr) 72px minmax(0,1.15fr) 72px minmax(0,1fr);align-items:center;margin:0 0 2.2rem}
.qf-head{margin-bottom:.6rem;font-weight:600;color:var(--gray);font-size:.85rem}
.qf-head span:nth-child(2){grid-column:3;text-align:center}.qf-head span:nth-child(3){grid-column:5}
.qf-col{display:flex;flex-direction:column;justify-content:center;gap:10px}
.qf-mid{display:flex}
.qf-box{display:flex;align-items:center;height:76px;box-sizing:border-box;padding:4px 10px;border:1px solid var(--lightgray);border-radius:6px;background:var(--light);color:var(--dark)!important;font-size:.82rem;line-height:1.25;overflow:hidden;text-decoration:none!important}
.qf-box:hover{border-color:var(--secondary)}
.qf-focus{height:100%;flex:1;flex-direction:column;align-items:stretch;justify-content:center;gap:6px;border:2px solid var(--secondary);font-weight:600;font-size:.92rem}
.qf-count{font-size:.72rem;font-weight:400;color:var(--gray)}
.qf-band{align-self:stretch;display:flex}.qf-bands{width:100%;fill:var(--secondary);opacity:.22}
.qf-empty{font-size:.8rem;color:var(--gray);font-style:italic}
.qf-mobile-label{display:none}
@media (max-width:640px){
 .qf-head{display:none}
 .qf-row{grid-template-columns:1fr;gap:8px;border-top:1px solid var(--lightgray);padding-top:1rem}
 .qf-band{display:none}.qf-col{min-height:0!important}.qf-mid{height:auto!important;order:-1}.qf-box{height:auto;min-height:44px}
 .qf-mobile-label{display:block;font-size:.75rem;font-weight:600;color:var(--gray);text-transform:uppercase}
}
</style>"""


def flow_page(edges: Mapping[str, Sequence[str]], labels: Mapping[str, str], href_prefix: str = "questions/") -> str:
    """The whole page as Markdown with inline HTML. `labels` maps id to the question text."""
    rows = flow_rows(edges)
    intro = ("Each row is one question. On the left, the questions it helps answer; on the right, "
             "the questions to answer first. Rows are sorted by how many questions depend on it.")
    head = ('<div class="qf-head"><span>Helps answer</span><span>Question</span>'
            "<span>Answer these first</span></div>")
    body = "\n".join(row_html(r, labels, href_prefix) for r in rows)
    return f"{intro}\n\n{STYLE}\n\n<div class=\"qf\">{head}\n{body}\n</div>\n"
