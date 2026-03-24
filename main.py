import time

import schedule
from config import MAX_ARTICLES, OUTPUT_FILE, RSS_FEEDS
from modules.cleaner import clean_text, is_valid_article
from modules.fetcher import fetch_rss_articles
from modules.output import display_results, save_to_excel
from modules.summarizer import summarize_all
from modules.telegram_bot import send_feed_digest
from rich.console import Console
from rich.panel import Panel

console = Console()


def run_pipeline():
    console.print(
        Panel.fit(
            "[bold cyan]🗞️  News Summarizer Bot[/bold cyan]\n"
            "[white]Powered by Groq (Llama3) + RSS Feeds[/white]",
            border_style="cyan",
        )
    )

    all_results = {}

    for feed_name, feed_url in RSS_FEEDS.items():
        console.print(f"\n[bold yellow]📡 Fetching: {feed_name}[/bold yellow]")

        articles = fetch_rss_articles(feed_url, MAX_ARTICLES)

        for article in articles:
            article["full_text"] = clean_text(article["full_text"])

        articles = [a for a in articles if is_valid_article(a["full_text"])]
        summaries = summarize_all(articles)

        if summaries:
            display_results(summaries, feed_name)
            all_results[feed_name] = summaries

    save_to_excel(all_results, OUTPUT_FILE)

    console.print("\n[bold cyan]📱 Telegram pe digest bhej raha hoon...[/bold cyan]")
    send_feed_digest(all_results)

    console.print("\n[bold green]✅ Pipeline complete![/bold green]")


# ✅ Sirf EK baar — GitHub Actions khud schedule karega
run_pipeline()
