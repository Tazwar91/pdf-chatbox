import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
DATA = ROOT / "data"
PDF_PATH = Path(os.getenv("PDF_PATH", DATA / "Machine_Learning_Essentials.pdf"))
INDEX_DIR = DATA / "index"
FIG_DIR = DATA / "figures"
FIG_DESC_PATH = DATA / "figure_descriptions.json"   # commit this file

LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")
VISION_MODEL = os.getenv("VISION_MODEL", LLM_MODEL)

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
MAX_CHUNK_CHARS = 1000      # ~250 tokens: small enough to be precise, big enough for a worked example
TOP_K = 6
MIN_DENSE_SCORE = 0.20      # below this the best hit is unrelated -> "I don't know" without calling the LLM
NOT_IN_BOOK = ("I don't know. The book \"Machine Learning Essentials\" does not contain "
               "an answer to this question.")
