"""Question -> retrieve -> LLM (JSON) -> Python does the maths -> answer + sources."""
from . import config, llm
from .mathsafe import MathError, fmt, safe_eval

SYSTEM = """You answer questions about the textbook "Machine Learning Essentials" using ONLY the numbered
excerpts supplied. You must never use outside knowledge, even if you are sure of it.

Return ONE JSON object, nothing else:
{
 "reasoning": "short step-by-step thinking using only the excerpts",
 "answerable": true | false,
 "false_premise": true | false,
 "answer": "final answer for the user",
 "calculation": null | {"expression": "...", "prefix": "", "suffix": ""},
 "used": [excerpt ids you actually relied on]
}

Rules
1. If the excerpts do not contain the answer, set answerable=false, answer="", used=[]. Do not guess.
2. If the question assumes something the book contradicts, set false_premise=true and say what the book really says.
3. Tables are in Markdown: read the correct row AND column. Figures are given as descriptions: follow them exactly
   (e.g. walk down a decision tree one split at a time using the numbers in the question).
4. NUMERIC QUESTIONS: find the book's formula/model, substitute the user's numbers, and put the arithmetic in
   "calculation.expression" using only numbers, + - * / ** ( ) and exp() log() sqrt(). Do NOT compute the result
   yourself: write {result} in "answer" where the number belongs (e.g. "The predicted price is {result}.").
   Use "prefix"/"suffix" for units such as "$" or "%". Mention the formula and the substituted values in "answer".
5. Be concise. Mention the table/figure/section you used."""


def _context(hits):
    parts = []
    for h in hits:
        tag = f"[{h['id']}] type={h['type']} section=\"{h['section']}\" page={h['page']}"
        if h["label"]:
            tag += f" label=\"{h['label']}\""
        parts.append(f"{tag}\n{h['text']}")
    return "\n\n---\n\n".join(parts)


def _source(h):
    return {"section": h["section"], "page": h["page"], "type": h["type"], "label": h["label"]}


def not_in_book():
    return {"answer": config.NOT_IN_BOOK, "sources": []}


def answer(question: str, retriever) -> dict:
    hits = retriever.search(question)
    if not hits or hits[0]["score"] < config.MIN_DENSE_SCORE:
        return not_in_book()

    result = llm.chat_json(SYSTEM, f"EXCERPTS:\n\n{_context(hits)}\n\nQUESTION: {question}")
    if not result.get("answerable") or not str(result.get("answer", "")).strip():
        return not_in_book()

    text = str(result["answer"]).strip()
    calc = result.get("calculation")
    if isinstance(calc, dict) and calc.get("expression"):
        try:
            value = safe_eval(calc["expression"])
            shown = f"{calc.get('prefix', '')}{fmt(value)}{calc.get('suffix', '')}"
            text = text.replace("{result}", shown) if "{result}" in text else f"{text} Result: {shown}."
            text += f"\n\nWorking (computed in Python): {calc['expression']} = {fmt(value)}"
        except MathError as e:
            text = text.replace("{result}", "(could not be computed)")
            text += f"\n\n(Arithmetic check failed: {e})"

    by_id = {h["id"]: h for h in hits}
    used = [by_id[i] for i in result.get("used", []) if isinstance(i, int) and i in by_id]
    used = used or hits[:1]
    seen, sources = set(), []
    for h in used:
        s = _source(h)
        key = (s["page"], s["label"], s["type"])
        if key not in seen:
            seen.add(key)
            sources.append(s)
    return {"answer": text, "sources": sources}
