"""Vector store (FAISS) + keyword search (BM25), fused. Also exact lookup of 'Table 3.5.1' style references."""
import json
import re

import numpy as np

from . import config

LABEL_RE = re.compile(r"\b(Table|Figure)\s+([A-Z]?\.?\d+(?:\.\d+)*)", re.I)
_model = None


def _embedder():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(config.EMBED_MODEL)
    return _model


def _embed(texts):
    return np.asarray(_embedder().encode(texts, normalize_embeddings=True, show_progress_bar=False), dtype="float32")


def _tok(s):
    """lower-case words and numbers; hyphens split ('house-price'); crude plural stripping ('prices' -> 'price')."""
    words = re.findall(r"[a-z]+|\d+(?:\.\d+)*", s.lower())
    return [w[:-1] if (len(w) > 3 and w.endswith("s") and not w.endswith("ss")) else w for w in words]


def build(chunks):
    import faiss
    config.INDEX_DIR.mkdir(parents=True, exist_ok=True)
    vecs = _embed([c["embed_text"] for c in chunks])
    index = faiss.IndexFlatIP(vecs.shape[1])      # cosine, because vectors are normalised
    index.add(vecs)
    faiss.write_index(index, str(config.INDEX_DIR / "faiss.index"))
    (config.INDEX_DIR / "chunks.json").write_text(json.dumps(chunks, indent=2, ensure_ascii=False), encoding="utf-8")


class Retriever:
    def __init__(self):
        import faiss
        from rank_bm25 import BM25Okapi
        self.index = faiss.read_index(str(config.INDEX_DIR / "faiss.index"))
        self.chunks = json.loads((config.INDEX_DIR / "chunks.json").read_text(encoding="utf-8"))
        self.bm25 = BM25Okapi([_tok(c["embed_text"]) for c in self.chunks])

    def search(self, question: str, k: int = config.TOP_K):
        q = _embed([question])
        n = min(20, len(self.chunks))
        scores, ids = self.index.search(q, n)
        dense = {int(i): float(s) for s, i in zip(scores[0], ids[0]) if i >= 0}
        bm = self.bm25.get_scores(_tok(question))
        bm_rank = list(np.argsort(bm)[::-1][:n])

        fused: dict[int, float] = {}
        for r, i in enumerate(ids[0]):
            fused[int(i)] = fused.get(int(i), 0) + 1 / (60 + r)
        for r, i in enumerate(bm_rank):
            if bm[i] > 0:
                fused[int(i)] = fused.get(int(i), 0) + 1 / (60 + r)

        # exact label mentions ("Table 3.5.1") are always included
        forced = []
        for kind, num in LABEL_RE.findall(question):
            want = f"{kind.capitalize()} {num}"
            forced += [c["id"] for c in self.chunks if c["label"].lower() == want.lower()]

        order = forced + [i for i, _ in sorted(fused.items(), key=lambda t: -t[1]) if i not in forced]
        out = []
        for i in order[:k]:
            s = dense.get(i)
            if s is None:
                s = float(self.index.reconstruct(int(i)) @ q[0])
            out.append({**self.chunks[i], "score": 1.0 if i in forced else s})
        return out
