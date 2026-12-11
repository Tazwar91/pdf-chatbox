"""Turn every figure into searchable text with a vision model; cache so graders need no vision key."""
import json

import pymupdf as fitz

from . import config, llm
from .extract import Element

PROMPT = """You are transcribing a figure from a machine-learning textbook so that a text-only
system can answer questions about it later.
Figure: {label} - {caption}
Text found inside the figure: {inner}

Describe EVERYTHING needed to answer questions about it, precisely:
- chart type, axis names, units, legend, curves/series and how they behave
- for a decision tree: every node, its exact split condition, which branch (yes/no, <=, >) leads where, and every leaf outcome
- for a network diagram: layers, number of nodes per layer, connections, activations, labels
- every number, label and annotation visible
Do not add outside knowledge. Plain text only."""


def _load():
    return json.loads(config.FIG_DESC_PATH.read_text(encoding="utf-8")) if config.FIG_DESC_PATH.exists() else {}


def describe_figures(elements: list[Element], pdf_path, force=False) -> dict:
    cache = _load()
    doc = None
    for e in elements:
        if e.kind != "figure" or (e.label in cache and not force):
            continue
        if not config.LLM_API_KEY:
            print(f"[warn] no LLM_API_KEY and no cached description for {e.label}")
            continue
        doc = doc or fitz.open(pdf_path)
        page = doc[e.page - 1]
        clip = fitz.Rect(e.clip) & page.rect if e.clip else page.rect
        png = page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5), clip=clip).tobytes("png")
        config.FIG_DIR.mkdir(parents=True, exist_ok=True)
        (config.FIG_DIR / f"{e.label.replace(' ', '_')}.png").write_bytes(png)
        try:
            desc = llm.describe_image(png, PROMPT.format(label=e.label, caption=e.caption, inner=e.inner_text or "n/a"))
        except llm.LLMError as err:
            print(f"[warn] vision failed for {e.label}: {err}")
            continue
        cache[e.label] = {"page": e.page, "description": desc}
        config.FIG_DESC_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[ok] described {e.label} (p.{e.page})")
    return cache
