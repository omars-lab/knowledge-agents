"""Text patterns that must never reach the public repo.

Shared by `scripts/public_check.py` (every tracked file) and the catalog checker (every public
vault note), so the rule lives in one place.
"""

import re

# A real user name: not "Shared", and not a "..." placeholder.
HOME_RE = re.compile(r"/Users/(?!Shared\b)[A-Za-z0-9_-][A-Za-z0-9._-]*/")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")

# Addresses that are safe to publish: placeholders and no-reply addresses.
EMAIL_OK = re.compile(
    r"@(example\.(com|org|net)|localhost(\.dev)?|local|[A-Za-z0-9.-]+\.test|company\.com|email\.com"
    r"|users\.noreply\.github\.com)$"
    r"|^noreply@anthropic\.com$"
    r"|^git@github\.com$",
    re.IGNORECASE,
)

# Where NotePlan keeps its files on a Mac; a public note must never name it.
NOTEPLAN_PATH_RE = re.compile(r"Noteplan3|co\.noteplan|iCloud~co~noteplan", re.IGNORECASE)

# Lines that look like a pasted transcript: a timestamp at the start, an SRT timing line,
# or YouTube's ">>" speaker-change mark.
TRANSCRIPT_LINE_RE = re.compile(
    r"^\s*(\[?\(?\d{1,2}:\d{2}(:\d{2})?([.,]\d+)?\)?\]?\s"
    r"|\d{2}:\d{2}:\d{2}[.,]\d{3}\s*-->"
    r"|>>\s)"
)


def bad_emails(text: str) -> list[str]:
    """Email addresses in text that are not placeholders or no-reply addresses."""
    return [m for m in EMAIL_RE.findall(text) if not EMAIL_OK.search(m)]
