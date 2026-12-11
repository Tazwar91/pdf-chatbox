# Architecture

## 1. Ingestion: PDF -> chunks -> index   (`python -m scripts.ingest`)

```
 Machine_Learning_Essentials.pdf (48 pages)
        |
        v
 app/extract.py   (PyMuPDF)
   |- text blocks : reading order; headers, page numbers, table of contents removed;
   |                section tracked from heading font size / numbering (e.g. "7.1 Decision Trees")
   |- tables      : find_tables() -> rows & columns kept -> cleaned -> Markdown, with
   |                "Table 3.5.1", caption, section, page
   |- figures     : found by "Figure x.y.z" caption + the drawing shapes next to it -> crop region
   |- formulas    : blocks with '=' and math symbols are tagged "formula"
        |
        v
 app/figures.py   figure region -> PNG -> detailed text description (vision model)
                  cached in data/figure_descriptions.json   (committed; runs without a vision key)
        |
        v
 app/chunking.py
   table   = 1 chunk   (never split)
   figure  = 1 chunk   (caption + description + text inside the figure)
   text    <= ~1000 chars, never across a page or section;
             formula stays with its paragraph; worked examples kept whole
   every chunk: type, section, page, label, caption, text
        |
        v
 app/index.py     MiniLM embeddings (normalised) -> FAISS index      + BM25 keyword index
        |
        v
 data/index/faiss.index + chunks.json
```

## 2. Question -> answer   (`POST /ask`)

```
 {"question": "..."}
        |
        v
 app/main.py  FastAPI: validate (empty/too long -> 422), error handling (LLM/index -> 503)
        |
        v
 Retriever    dense top-20 (FAISS)  +  BM25 top-20   ->  reciprocal-rank fusion  ->  top 6 chunks
              (+ any "Table x.y.z" / "Figure x.y.z" named in the question is always included)
        |
        |--- best cosine similarity < 0.20 ? ----> "I don't know", sources = []   (LLM not called)
        v
 app/qa.py    LLM (Gemini, temperature 0) sees ONLY the 6 numbered excerpts
              returns JSON: answerable | false_premise | answer | calculation | used[]
        |
        |--- answerable = false ----------------> "I don't know", sources = []
        |
        |--- calculation = {"expression": "40 + 2.1*70 - 1.5*5"}
        |         v
        |    app/mathsafe.py   restricted evaluator (Python does the arithmetic) -> 179.5
        |         v  number + "Working: ..." inserted into the answer
        v
 {"answer": "...", "sources": [{"section", "page", "type": text|table|figure|formula, "label"}]}
        (only the excerpts the LLM actually used)
```

## Files
| File | Job |
|---|---|
| `app/extract.py` | PDF -> text / table / figure / formula elements |
| `app/figures.py` | figure -> text description (vision model, cached) |
| `app/chunking.py` | elements -> chunks |
| `app/index.py` | embeddings, FAISS, BM25, retrieval |
| `app/qa.py` | prompt, LLM call, maths, sources |
| `app/mathsafe.py` | safe arithmetic |
| `app/llm.py` | OpenAI-compatible LLM client with retries |
| `app/main.py` | FastAPI app |
| `scripts/ingest.py`, `scripts/evaluate.py` | build the index; run the 22 test questions |
