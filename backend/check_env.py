import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")

print("API KEY =", os.getenv("GOOGLE_MAPS_API_KEY"))