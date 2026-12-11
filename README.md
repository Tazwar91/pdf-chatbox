# ML Essentials PDF Chatbot

A FastAPI chatbot that answers questions **only** from `Machine_Learning_Essentials.pdf` (48 pages).
It reads text, tables, figures and formulas, does arithmetic in Python, cites section / page / table / figure,
and says "I don't know" when the book has no answer.

## How to run
```bash
python -m venv .venv
.venv\Scripts\activate            # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # then put your key in LLM_API_KEY (never commit .env)
# put Machine_Learning_Essentials.pdf in data/
python -m scripts.ingest --no-vision      # PDF -> chunks -> FAISS index (uses saved figure descriptions)
uvicorn app.main:app --reload             # open http://127.0.0.1:8000/docs
```
Call it:
```bash
curl -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" \
     -d '{"question":"Which algorithms are slow to scale to big data?"}'
```
Response: `{"answer": "...", "sources": [{"section": "...", "page": 47, "type": "table", "label": "Table A.1.1"}]}`.
If the book has no answer, `sources` is `[]`. `GET /health` shows whether the index is loaded.

Other commands: `pytest -q` (maths tests) and `python -m scripts.evaluate` (22 test questions -> `tests/results.md`).

**What I used:** Python, FastAPI, PyMuPDF (extraction), sentence-transformers `all-MiniLM-L6-v2` (embeddings), FAISS (vector store),
BM25 (keyword search), and the Google Gemini API through its OpenAI-compatible endpoint
(`gemini-flash-latest`, set in `.env`; the model name is configurable because Google renames models often).
Optional: `.env` can point to Groq or any OpenAI-compatible server.

## Main choices

**Extraction.** PyMuPDF reads each page. Running headers, page numbers and the table-of-contents pages are removed.
Section names come from heading font size/numbering and are carried forward, so every piece of content knows its section and PDF page.

**Tables.** `find_tables()` finds the table; I keep rows and columns and store it as one Markdown table, so a row such as
"k-nearest neighbours | medium | yes | slow" is never flattened into a sentence. A clean-up step (`_tidy_rows`) glues wrapped cell lines back
together, joins hyphenated words ("re-" + "gression"), merges split header cells and rebuilds the small confusion matrix.
Each table is linked to its number, caption, section and page (e.g. Table A.1.1, p. 47). A table is always exactly one chunk.

**Figures.** The figures are vector drawings, so they are not image files. I find each figure from its caption ("Figure 7.1.1: ..."),
locate the cluster of drawing shapes next to it (ignoring shaded boxes and page rules), and render that region to a PNG.
Each figure is turned into searchable text: a detailed description (every node, split, axis, curve, number) stored with its caption,
number, section and page as one chunk. `scripts/ingest.py` can create the descriptions with a vision model (`--force-vision`).
For this submission the 18 descriptions in `data/figure_descriptions.json` were written by Claude (a vision-capable model)
from looking at the rendered figures, and committed so the tool runs without a vision API (see AI_USAGE.md).

**Chunks.** Text chunks are at most ~1000 characters (~250 tokens): small enough that an embedding represents one idea, large enough to hold
a definition or a worked example. Chunks never cross a page or a section, so each has one exact citation. A formula stays with the paragraph before it,
and "Worked Example" paragraphs are kept whole. Tables and figures are never split. Small overlap (one short paragraph) between neighbouring text chunks.
Result: about 170 chunks.

**Search.** Each chunk is embedded and stored in FAISS (cosine similarity). A BM25 keyword search runs in parallel, and the two rankings are fused
(reciprocal rank fusion); the top 6 chunks go to the LLM. If the question names "Table 3.5.1" or "Figure 7.1.1", that chunk is always included.

**Answering.** The LLM is told to use only the numbered excerpts and to reply in JSON: `answerable`, `false_premise`, `answer`, `calculation`, `used`.
The `sources` list only contains the excerpts the LLM says it used.

**Maths.** For a calculation the LLM finds the book's formula and writes only the expression (e.g. `40 + 2.1*70 - 1.5*5`);
`app/mathsafe.py` evaluates it with a restricted AST evaluator (no `eval`, only numbers, + - * / ** and exp/log/sqrt), and the number is inserted into the answer
together with the working. The LLM never does the arithmetic.

**"I don't know" and false premises.** Two guards: (1) if the best match has cosine similarity below 0.20, the tool refuses without calling the LLM;
(2) the LLM must return `answerable: false` when the excerpts do not contain the answer. Both give the same message and `sources: []`.
If a question assumes something the book contradicts (e.g. "Why does ridge set weights to zero?"), the prompt tells the LLM to say what the book really says.

**API.** `POST /ask` with `{"question": "..."}`. Empty/blank/too-long question -> 422; LLM failure or rate limit -> 503; index missing -> 503;
unexpected error -> 500. The key is read from the environment (`.env`, not in Git).

## What does not work well yet
- **Figure facts are only as good as the saved descriptions.** Values read off plots are approximate (e.g. the early-stopping epoch is about 76); a detail missing from a description cannot be answered.
- **Formulas** come out of the PDF text layer linearised (fractions are split across lines). They stay in the chunk and the LLM can usually read them, but this is fragile.
- **Questions that need two separate places** (e.g. a definition on one page and numbers on another) depend on both chunks reaching the top 6.
- **The 0.20 refusal threshold is not carefully tuned**; very short or oddly phrased questions can be refused wrongly, and off-topic questions about ML could be let through to the LLM (which then still has to say it is not in the excerpts).
- No chat history (each question is independent), no streaming, no web page; the free Gemini tier has rate limits (a 429 shows up as a 503 from the API).
- Only 22 test questions, so the accuracy numbers are rough. *(Add anything else you saw in your own tests.)*
