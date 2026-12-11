"""PDF -> ordered 'elements' (text / formula / table / figure) with section, page, label, caption.

Tables:  PyMuPDF find_tables() -> rows/cols kept -> Markdown (structure survives).
Figures: the book draws figures as vectors, so we locate them from their caption
         ("Figure 7.1.1: ..."), find the cluster of drawing shapes next to it, and remember
         the clip rectangle so figures.py can render and describe that region.
"""
import re
import statistics
from dataclasses import dataclass, field

import pymupdf as fitz  # PyMuPDF

CAP_RE = re.compile(r"^(Table|Figure)\s+([A-Z]?\.?\d+(?:\.\d+)*)\s*[:.\-–—]?\s*(.*)$", re.S)
HEAD_RE = re.compile(r"^((?:\d+|[A-Z])(?:\.\d+)*)\.?\s+[A-Za-z].{1,80}$")
NOISE_RE = re.compile(r"^(NidusLab\s*\|.*|Page\s+\d+)$", re.I)
FORMULA_RE = re.compile(r"=.*[×÷∑√σθβλμ∂²^/+\-−*]|exp\(|log\(|\bP\(")


@dataclass
class Element:
    kind: str                 # text | formula | table | figure
    page: int
    section: str
    text: str
    label: str = ""           # "Table 3.5.1" / "Figure 7.1.1"
    caption: str = ""
    clip: tuple | None = None  # figure region (x0, y0, x1, y1)
    inner_text: str = ""      # text found inside a figure (axis labels, node labels...)


def _clean(s: str) -> str:
    s = re.sub(r"\s+", " ", (s or "").replace("\n", " ")).strip()
    return re.sub(r"\b(\w) -(?=\w)", r"\1-", s)      # "k -NN" -> "k-NN"


KEEP_HYPHEN = {"long", "low", "high", "policy", "non", "semi", "self", "k"}


def _join(a: str, b: str) -> str:
    """Join two wrapped fragments of one cell ('re-' + 'gression' -> 'regression')."""
    a, b = a.strip(), b.strip()
    if not a or not b:
        return a or b
    if a.endswith("-"):
        words = a[:-1].split()
        return a + b if (words and words[-1].lower() in KEEP_HYPHEN) else a[:-1] + b
    if a.endswith("–"):
        return a + b
    return a + " " + b


def _tidy_rows(rows):
    rows = [["" if c is None else str(c) for c in r] for r in rows]
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]

    small = len(rows) < 6
    if small:   # e.g. confusion matrix: one raw row holds several visual rows ("Positive\nNegative")
        out = []
        for r in rows:
            parts = [c.split("\n") if c else [""] for c in r]
            counts = {len(p) for p in parts[1:] if p != [""]}
            if len(counts) == 1 and counts.pop() >= 2:
                n = len(parts[1] if parts[1] != [""] else next(p for p in parts[1:] if p != [""]))
                for k in range(n):
                    out.append([(p[k] if k < len(p) else "") if j else (p[0] if k == 0 else "") for j, p in enumerate(parts)])
            else:
                out.append(r)
        rows = out
    rows = [[_clean(c) for c in r] for r in rows]

    if small and len(rows) >= 2 and sum(1 for c in rows[0] if c) == 1 and sum(1 for c in rows[1] if c) >= 2:
        span_j = next(j for j, c in enumerate(rows[0]) if c)          # spanning header ("Predicted")
        rows[1] = [f"{rows[0][span_j]} {c}" if (c and j >= span_j) else c for j, c in enumerate(rows[1])]
        rows = rows[1:]

    if len(rows) >= 5:   # merge columns that are mutually exclusive in the body (header fragment columns)
        changed = True
        while changed:
            changed = False
            for j in range(len(rows[0]) - 1):
                body = rows[2:]
                if (len(body) >= 3 and all(not (r[j] and r[j + 1]) for r in body)
                        and (not any(r[j + 1] for r in body) or not any(r[j] for r in body))):
                    rows = [r[:j] + [_join(r[j], r[j + 1])] + r[j + 2:] for r in rows]
                    changed = True
                    break

    if not small:        # wrapped lines of a cell became extra rows: glue them back
        out = []
        for r in rows:
            if out and ((not r[0] and any(r)) or out[-1][0].rstrip().endswith("-")):
                out[-1] = [_join(a, b) for a, b in zip(out[-1], r)]
            else:
                out.append(r)
        rows = out
    return rows


def _md_table(rows) -> str:
    rows = _tidy_rows(rows)
    n_head = sum(1 for c in rows[0] if c)
    if n_head >= 2 and all(sum(1 for c in r if c) in (n_head, 0) for r in rows):
        rows = [[c for c in r if c] for r in rows if any(r)]          # staggered merged cells -> compact
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    keep = [j for j in range(width) if any(r[j] for r in rows)]      # drop empty merged-cell columns
    rows = [[r[j] for j in keep] for r in rows]
    width = len(keep)
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(out)


def _union(rects):
    u = fitz.Rect(rects[0])
    for r in rects[1:]:
        u |= r
    return u


def _figure_region(page, cap: fitz.Rect, table_boxes, other_caps=()):
    ph = page.rect.height
    rects = []
    for d in page.get_drawings():
        r = fitz.Rect(d["rect"])
        if r.y1 < 60 or r.y0 > ph - 50:                       # header / footer rules
            continue
        if r.width > page.rect.width * 0.9 and r.height < 3:   # full-width rules
            continue
        if d.get("fill") and r.width > 0.6 * page.rect.width and r.height > 20 and len(d["items"]) <= 5:
            continue                                            # shaded Definition / Key Idea / Example boxes
        if r.width < 8 and r.height > 20 and r.x0 < 62:         # the coloured bar at the box's left edge
            continue
        if any(r.intersects(tb) for tb in table_boxes):         # table borders
            continue
        rects.append(r)
    up = max([cap.y0 - 420] + [c.y1 for c in other_caps if c.y1 <= cap.y0])
    down = min([cap.y1 + 420] + [c.y0 for c in other_caps if c.y0 >= cap.y1])
    above = [r for r in rects if r.y1 <= cap.y0 + 2 and r.y0 >= up - 1]
    below = [r for r in rects if r.y0 >= cap.y1 - 2 and r.y1 <= down + 1]
    area = lambda rs: sum(r.get_area() for r in rs)
    gap_a = cap.y0 - max(r.y1 for r in above) if above else 1e9
    gap_b = min(r.y0 for r in below) - cap.y1 if below else 1e9
    pick = above if gap_a <= gap_b else below          # the figure nearest to its caption
    if not pick:
        return None
    return _union(pick) + (-12, -12, 12, 12)


def extract(pdf_path) -> list[Element]:
    doc = fitz.open(pdf_path)            # raises if unreadable -> caller handles
    if doc.page_count == 0:
        raise ValueError("PDF has no pages")

    sizes = [s["size"] for p in doc for b in p.get_text("dict")["blocks"] if b["type"] == 0
             for l in b["lines"] for s in l["spans"] if s["text"].strip()]
    body = statistics.median(sizes) if sizes else 10.0

    elements: list[Element] = []
    section = "Front matter"

    for pno, page in enumerate(doc, start=1):
        # ---- tables
        tables = []
        try:
            for t in page.find_tables().tables:
                rows = t.extract()
                is_toc = any(re.search(r"\.\s?\.\s?\.\s?\.", str(c or "")) for r in rows for c in r)
                if rows and not is_toc and len(rows) >= 2 and max(len(r) for r in rows) >= 2:
                    tables.append((fitz.Rect(t.bbox), rows))
        except Exception:
            pass
        table_boxes = [b for b, _ in tables]

        # ---- text blocks
        blocks = []
        for b in page.get_text("dict")["blocks"]:
            if b["type"] != 0:
                continue
            spans = [s for l in b["lines"] for s in l["spans"] if s["text"].strip()]
            text = _clean(" ".join(s["text"] for l in b["lines"] for s in l["spans"]))
            if not text or NOISE_RE.match(text):
                continue
            rect = fitz.Rect(b["bbox"])
            top_size = max(s["size"] for s in spans)
            if rect.y1 < 62 and top_size < body + 8:                       # running header
                continue
            if rect.y0 > page.rect.height - 70 and re.fullmatch(r"\d+|[ivxlc]+", text):   # page number
                continue
            if any((rect & tb).get_area() > 0.5 * rect.get_area() for tb in table_boxes):
                continue
            big = max(s["size"] for s in spans) >= body + 0.8
            bold_all = all((s["flags"] & 16) or "bold" in s["font"].lower() for s in spans)
            sentence_like = text.endswith(".") or ". " in text      # list items / paragraphs, not headings
            is_head = bool(HEAD_RE.match(text)) and (big or (bold_all and not sentence_like))
            blocks.append({"rect": rect, "text": text, "heading": is_head, "size": max(s["size"] for s in spans)})
        blocks.sort(key=lambda x: (round(x["rect"].y0), x["rect"].x0))
        merged, pending = [], None
        for bl in blocks:                       # chapter opener: huge number block + huge title block
            if bl["size"] >= body + 8 and bl["rect"].y0 < 300:
                if re.fullmatch(r"\d+|[A-Z]", bl["text"]):
                    pending = bl["text"]
                    continue
                bl["text"] = f"{pending} {bl['text']}" if pending and not bl["text"][:1].isdigit() else bl["text"]
                bl["heading"], pending = True, None
            merged.append(bl)
        blocks = merged

        # captions
        caps = []
        for bl in blocks:
            m = CAP_RE.match(bl["text"])
            if m and not bl["heading"]:
                bl["cap"] = m
                caps.append(bl)

        # figure regions + inner text
        fig_items = []
        for bl in caps:
            if bl["cap"].group(1) != "Figure":
                continue
            clip = _figure_region(page, bl["rect"], table_boxes, [c["rect"] for c in caps if c is not bl])
            fig_items.append((bl, clip))
        best = {}
        for bl, clip in fig_items:                     # "Figure 3.3.1 shows ..." in body text is not a caption
            lab = bl["cap"].group(2)
            score = (clip is not None, -len(bl["text"]))
            if lab not in best or score > best[lab][0]:
                best[lab] = (score, bl)
        fig_items = [(bl, clip) for bl, clip in fig_items if best[bl["cap"].group(2)][1] is bl]
        inside = set()
        for bl, clip in fig_items:
            if clip is None:
                continue
            for other in blocks:
                if other is not bl and "cap" not in other and (other["rect"] & clip).get_area() > 0.6 * other["rect"].get_area():
                    inside.add(id(other))

        def section_at(y):
            s = section
            for bl in blocks:
                if bl["heading"] and bl["rect"].y0 < y:
                    s = bl["text"]
            return s

        # ---- emit in reading order
        used_caps = set()
        page_items = []   # (y, order, Element)
        for rect, rows in tables:
            label = caption = ""
            best = None
            for bl in caps:
                if bl["cap"].group(1) == "Table":
                    dist = min(abs(bl["rect"].y1 - rect.y0), abs(bl["rect"].y0 - rect.y1))
                    if dist < 70 and (best is None or dist < best[0]):
                        best = (dist, bl)
            if best:
                bl = best[1]
                used_caps.add(id(bl))
                label = f"Table {bl['cap'].group(2)}"
                caption = _clean(bl["cap"].group(3))
            page_items.append((rect.y0, Element("table", pno, section_at(rect.y0), _md_table(rows), label, caption)))
        for bl, clip in fig_items:
            used_caps.add(id(bl))
            inner = " | ".join(o["text"] for o in blocks if id(o) in inside and clip and (o["rect"] & clip).get_area() > 0)
            page_items.append((bl["rect"].y0, Element(
                "figure", pno, section_at(bl["rect"].y0), "", f"Figure {bl['cap'].group(2)}",
                _clean(bl["cap"].group(3)), tuple(clip) if clip else None, inner)))
        for bl in blocks:
            if bl["heading"] or id(bl) in used_caps or id(bl) in inside:
                continue
            kind = "formula" if (len(bl["text"]) < 300 and FORMULA_RE.search(bl["text"])) else "text"
            page_items.append((bl["rect"].y0, Element(kind, pno, section_at(bl["rect"].y0), bl["text"])))
        page_items.sort(key=lambda t: t[0])
        elements += [e for _, e in page_items]

        for bl in blocks:                     # carry section across pages
            if bl["heading"]:
                section = bl["text"]
    return elements
