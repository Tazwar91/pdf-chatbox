"""Elements -> chunks.

Rules
  * a table = 1 chunk, a figure = 1 chunk (never split)
  * a formula is glued to the paragraph before it; "Example ..." / "...:" paragraphs are glued
    to what follows, so worked examples stay whole (a unit is never cut)
  * text chunks hold up to MAX_CHUNK_CHARS, never cross a page or a section
    (so every chunk has one exact page + section to cite)
"""
import re

from . import config
from .extract import Element

EXAMPLE_START = re.compile(r"^(worked example|example|solution|for example)\b", re.I)


def _glue_with_previous(prev: Element, cur: Element) -> bool:
    if cur.kind == "formula":
        return True
    t = prev.text.strip()
    if prev.kind == "formula" and len(cur.text) < 60:      # fraction parts / equation numbers
        return True
    return t.endswith(":") or (EXAMPLE_START.match(t) is not None and len(t) < 200)


def _units(group: list[Element]) -> list[list[Element]]:
    units: list[list[Element]] = []
    for e in group:
        if units and _glue_with_previous(units[-1][-1], e):
            units[-1].append(e)
        else:
            units.append([e])
    return units


def _size(units) -> int:
    return sum(len(x.text) for u in units for x in u)


def build_chunks(elements: list[Element], descriptions: dict) -> list[dict]:
    chunks: list[dict] = []

    def add(kind, section, page, label, caption, text, extra=""):
        header = f"{section} (page {page})" + (f" - {label}: {caption}" if label else "")
        chunks.append({"id": len(chunks), "type": kind, "section": section, "page": page,
                       "label": label, "caption": caption, "text": text,
                       "embed_text": f"{header}\n{text}\n{extra}".strip()})

    def add_text(units, page, section):
        body = "\n".join(" ".join(x.text for x in u) for u in units)
        has_formula = any(x.kind == "formula" for u in units for x in u)
        add("formula" if has_formula else "text", section, page, "", "", body)

    i = 0
    while i < len(elements):
        e = elements[i]
        if e.kind == "table":
            rows = e.text.split("\n")[2:]
            head = f"{e.label}: {e.caption}\n" if e.label else ""
            add("table", e.section, e.page, e.label, e.caption, head + e.text, " ".join(rows))
            i += 1
        elif e.kind == "figure":
            desc = descriptions.get(e.label, {}).get("description", "")
            body = f"{e.label}: {e.caption}\nDescription: {desc or '(not available)'}"
            if e.inner_text:
                body += f"\nText inside figure: {e.inner_text}"
            add("figure", e.section, e.page, e.label, e.caption, body)
            i += 1
        else:
            j, group = i, []
            while (j < len(elements) and elements[j].kind in ("text", "formula")
                   and elements[j].page == e.page and elements[j].section == e.section):
                group.append(elements[j])
                j += 1
            buf: list[list[Element]] = []
            for u in _units(group):
                if buf and _size(buf) + _size([u]) > config.MAX_CHUNK_CHARS:
                    add_text(buf, e.page, e.section)
                    last = buf[-1]
                    buf = [last] if _size([last]) < 250 else []   # small overlap
                buf.append(u)
            if buf:
                add_text(buf, e.page, e.section)
            i = j
    return chunks
