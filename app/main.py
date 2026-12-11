import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

from . import config, qa
from .llm import LLMError

log = logging.getLogger("pdfbot")
state = {"retriever": None, "error": None}


@asynccontextmanager
async def lifespan(app):
    try:
        from .index import Retriever
        state["retriever"] = Retriever()
    except Exception as e:            # index missing / corrupt
        state["error"] = f"Index not available ({e}). Run: python -m scripts.ingest"
        log.error(state["error"])
    yield


app = FastAPI(title="ML Essentials PDF chatbot", lifespan=lifespan)


class AskRequest(BaseModel):
    question: str = Field(..., max_length=2000)

    @field_validator("question")
    @classmethod
    def not_blank(cls, v):
        v = v.strip()
        if not v:
            raise ValueError("question must not be empty")
        return v


class Source(BaseModel):
    section: str
    page: int
    type: str
    label: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]


@app.get("/health")
def health():
    return {"status": "ok" if state["retriever"] else "no_index", "detail": state["error"]}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    if state["retriever"] is None:
        raise HTTPException(503, state["error"] or "Index not loaded")
    try:
        return qa.answer(req.question, state["retriever"])
    except LLMError as e:
        raise HTTPException(503, f"LLM error: {e}")
    except Exception as e:
        log.exception("unexpected error")
        return JSONResponse(status_code=500, content={"detail": "Internal error while answering"})
