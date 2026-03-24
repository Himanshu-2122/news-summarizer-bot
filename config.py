import os

from dotenv import load_dotenv

load_dotenv()

# Groq Settings
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# ✅ Telegram Settings (naya add karo)
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# News RSS Feeds
RSS_FEEDS = {
    "Technology": "https://feeds.feedburner.com/TechCrunch",
    "World News": "http://feeds.bbci.co.uk/news/world/rss.xml",
    "India": "https://feeds.feedburner.com/ndtvnews-top-stories",
    "Business": "https://feeds.feedburner.com/entrepreneur/latest",
    "AI News": "https://techcrunch.com/category/artificial-intelligence/feed/",
}

MAX_ARTICLES = 5
OUTPUT_FILE = "output/summaries.xlsx"
