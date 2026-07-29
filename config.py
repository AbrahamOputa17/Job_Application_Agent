import os
from dotenv import load_dotenv

# Load values from .env file
load_dotenv()

# -----------------------------
# API KEYS
# -----------------------------
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")

# -----------------------------
# DATABASE
# -----------------------------
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///database/jobs.db"
)

# -----------------------------
# LLM SETTINGS
# -----------------------------
LLM_MODEL = "gpt-5.5"
EMBEDDING_MODEL = "text-embedding-3-large"
TEMPERATURE = 0.3

# -----------------------------
# JOB SEARCH SETTINGS
# -----------------------------
SEARCH_KEYWORDS = [
    "AI Engineer",
    "Machine Learning Engineer",
    "LLM Engineer",
    "RAG Engineer"
]

SEARCH_LOCATION = "Remote"
POSTED_WITHIN_HOURS = 24
MIN_MATCH_SCORE = 0.80
MAX_APPLICATIONS_PER_RUN = 20

# -----------------------------
# FILE PATHS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RESUME_PATH = os.path.join(BASE_DIR, "resume", "master_resume.pdf")
COVER_LETTER_TEMPLATE = os.path.join(
    BASE_DIR,
    "resume",
    "templates",
    "cover_letter.txt"
)

# -----------------------------
# BROWSER AUTOMATION
# -----------------------------
HEADLESS = True
BROWSER_TIMEOUT = 30000  # milliseconds

# -----------------------------
# NOTIFICATIONS
# -----------------------------
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# -----------------------------
# LOGGING
# -----------------------------
LOG_LEVEL = "INFO"
LOG_FILE = os.path.join(BASE_DIR, "logs", "agent.log")