import os
from dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
PROXY = os.getenv("PROXY")
if not TOKEN:
    raise ValueError("BOT_TOKEN is not set in the environment variables.")
