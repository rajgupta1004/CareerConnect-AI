import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

# Load D:\project\APNA\Backend.env (project root)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
ENV_PATH = PROJECT_ROOT / "Backend.env"
load_dotenv(ENV_PATH)

MONGODB_URI = os.getenv("MONGODB_URI", "")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE", "apnaclone")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "apna")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# connect=False defers socket/DNS resolution until first actual DB operation
client = MongoClient(MONGODB_URI, connect=False, serverSelectionTimeoutMS=10000) if MONGODB_URI else None
db = client[MONGODB_DATABASE] if client is not None else None

