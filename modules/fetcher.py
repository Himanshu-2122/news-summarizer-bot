import feedparser
import requests
from bs4 import BeautifulSoup
from rich.console import Console

console = Console()


def fetch_rss_articles(feed_url: str, max_articles: int = 5) -> list[dict]:
    """RSS feed se articles fetch karo"""
    try:
        feed = feedparser.parse(feed_url)
        articles = []

        for entry in feed.entries[:max_articles]:
            article = {
                "title": entry.get("title", "No Title"),
                "link": entry.get("link", ""),
                "summary": entry.get("summary", ""),
                "published": entry.get("published", "Unknown Date"),
            }

            # Full article text fetch karo
            full_text = scrape_article_text(article["link"])
            article["full_text"] = full_text if full_text else article["summary"]

            articles.append(article)

        console.print(f"[green]✓ Fetched {len(articles)} articles[/green]")
        return articles

    except Exception as e:
        console.print(f"[red]✗ Feed fetch error: {e}[/red]")
        return []


def scrape_article_text(url: str) -> str:
    """Article ka full text scrape karo"""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.content, "html.parser")

        # Remove ads & scripts
        for tag in soup(["script", "style", "nav", "footer", "aside"]):
            tag.decompose()

        # Main content extract karo
        paragraphs = soup.find_all("p")
        text = " ".join([p.get_text() for p in paragraphs])

        return text[:3000]  # First 3000 chars enough for summary

    except Exception:
        return ""
