"""python -m scripts.ingest [--no-vision] [--force-vision]
PDF -> elements -> figure descriptions (cached) -> chunks -> FAISS index. Also writes data/extracted_preview.md
so you can LOOK at what was extracted from every page (the task's first tip)."""
import argparse
import sys
from collections import Counter

from app import config
from app.chunking import build_chunks
from app.extract import extract
from app.figures import describe_figures
from app.index import build


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-vision", action="store_true", help="use cached figure descriptions only")
    ap.add_argument("--force-vision", action="store_true", help="re-describe all figures")
    a = ap.parse_args()

    if not config.PDF_PATH.exists():
        sys.exit(f"PDF not found: {config.PDF_PATH}")
    try:
        elements = extract(config.PDF_PATH)
    except Exception as e:
        sys.exit(f"Cannot read PDF: {e}")

    counts = Counter(e.kind for e in elements)
    print("extracted:", dict(counts), "(expected ~15 tables, ~18 figures)")

    for e in elements:
        if e.kind in ("table", "figure"):
            print(f"  p.{e.page:>2}  {e.kind:<6} {e.label or '(NO LABEL)':<14} {e.caption[:60]}")

    has_cache = config.FIG_DESC_PATH.exists()
    if not a.no_vision and not config.LLM_API_KEY and not has_cache:
        sys.exit("\nLLM_API_KEY not found. Check that the file is named exactly '.env' (not '.env.txt') and sits in "
                 f"{config.ROOT}, that it contains LLM_API_KEY=your_key, and that it is saved.")
    if a.no_vision:
        import json
        desc = json.loads(config.FIG_DESC_PATH.read_text(encoding="utf-8")) if config.FIG_DESC_PATH.exists() else {}
    else:
        desc = describe_figures(elements, config.PDF_PATH, force=a.force_vision)

    chunks = build_chunks(elements, desc)
    build(chunks)
    print(f"{len(chunks)} chunks indexed -> {config.INDEX_DIR}")

    with open(config.DATA / "extracted_preview.md", "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(f"## [{c['id']}] {c['type']} | p.{c['page']} | {c['section']} | {c['label']}\n\n{c['text']}\n\n")
    print("preview written to data/extracted_preview.md")


if __name__ == "__main__":
    main()
