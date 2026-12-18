from __future__ import annotations

import re

YES = {"yes", "y", "true"}
NO = {"no", "n", "false"}


def parse_yes_no(text: str, protocol: str = "anywhere") -> str:
    t = (text or "").strip()
    if not t:
        return "unparseable"
    if protocol == "first_word":
        first = re.split(r"[\s,.;:!?]+", t, maxsplit=1)[0]
        first = first.strip("\"'`*()[]").lower()
        if first in YES:
            return "yes"
        if first in NO:
            return "no"
        return "unparseable"

    first = re.split(r"[.!?\n]", t)[0].lower()
    tokens = re.findall(r"[^\W\d_]+", first)
    for tok in tokens[:8]:
        tl = tok.lower()
        if tl in YES:
            return "yes"
        if tl in NO:
            return "no"
    low = t.lower()
    if re.search(r"\byes\b", low):
        return "yes"
    if re.search(r"\bno\b", low):
        return "no"
    return "unparseable"
