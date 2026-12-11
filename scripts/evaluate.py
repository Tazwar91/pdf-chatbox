"""python -m scripts.evaluate            (calls the pipeline directly)
Fills tests/results.md. A test passes if: every string in expect_all is in the answer (case-insensitive),
at least one of expect_any is, and for unanswerable questions the sources list is empty."""
import json
from pathlib import Path

from app import qa
from app.index import Retriever
from app.llm import LLMError

ROOT = Path(__file__).resolve().parent.parent


def check(t, out):
    ans = out["answer"].lower()
    if t.get("unanswerable"):
        return not out["sources"]
    if any("TODO" in s for s in t.get("expect_all", []) + t.get("expect_any", [])):
        return None
    ok = all(s.lower() in ans for s in t.get("expect_all", []))
    if t.get("expect_any"):
        ok = ok and any(s.lower() in ans for s in t["expect_any"])
    if t.get("expect_page") and out["sources"]:
        ok = ok and any(s["page"] == t["expect_page"] for s in out["sources"])
    return ok


def main():
    tests = json.loads((ROOT / "tests/questions.json").read_text(encoding="utf-8"))
    r = Retriever()
    rows, by_type = [], {}
    for t in tests:
        try:
            out = qa.answer(t["question"], r)
        except LLMError as e:
            out = {"answer": f"LLM ERROR: {e}", "sources": []}
        res = check(t, out)
        label = "SKIP (fill expectation)" if res is None else ("PASS" if res else "FAIL")
        by_type.setdefault(t["type"], []).append(res)
        rows.append(f"| {t['id']} | {t['type']} | {t['question']} | {label} | {out['answer'][:160].replace(chr(10), ' ')} | "
                    f"{', '.join(str(s['page']) + ' ' + s['label'] for s in out['sources'])} |")
    summary = []
    for k, v in by_type.items():
        graded = [x for x in v if x is not None]
        summary.append(f"- **{k}**: {sum(graded)}/{len(graded)} correct ({len(v) - len(graded)} not yet graded)")
    md = "\n".join(summary) + "\n\n| id | type | question | result | answer (truncated) | sources |\n|---|---|---|---|---|---|\n" + "\n".join(rows)
    (ROOT / "tests/results.md").write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
