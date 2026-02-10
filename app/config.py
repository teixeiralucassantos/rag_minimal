import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

DATA_DIR = os.path.join(BASE_DIR, "app", "data")
EMBED_DIR = os.path.join(BASE_DIR, "app", "embeddings")
LOG_DIR = os.path.join(BASE_DIR, "app", "logs")

EMBED_MODEL = "all-MiniLM-L6-v2"

LLM_TEMPERATURE = 0.2
