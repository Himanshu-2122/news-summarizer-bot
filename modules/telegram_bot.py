import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from rich.console import Console

console = Console()


def send_to_telegram(message: str) -> bool:
    """Ek message Telegram pe bhejo"""
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": "HTML",  # bold/italic support
        }
        response = requests.post(url, data=payload, timeout=10)

        if response.status_code == 200:
            console.print("[green]✓ Telegram message sent![/green]")
            return True
        else:
            console.print(f"[red]✗ Telegram error: {response.text}[/red]")
            return False

    except Exception as e:
        console.print(f"[red]✗ Telegram failed: {e}[/red]")
        return False


def format_summary_for_telegram(summary: dict, feed_category: str) -> str:
    """Summary ko Telegram ke liye format karo"""

    # Sentiment emoji
    emoji_map = {"Positive": "🟢", "Negative": "🔴", "Neutral": "🟡"}
    sentiment_emoji = emoji_map.get(summary.get("sentiment", ""), "⚪")

    message = f"""
📰 <b>{feed_category}</b> | {sentiment_emoji} {summary.get("sentiment", "")}

<b>{summary.get("title", "")}</b>

📝 <b>Summary:</b>
{summary.get("summary", "")}

{summary.get("keypoints", "")}

🔗 <a href="{summary.get("link", "")}">Poora article padho</a>
"""
    return message.strip()


def send_feed_digest(all_results: dict):
    """Saare feeds ka ek digest bhejo"""

    total = sum(len(v) for v in all_results.values())

    # Header message
    header = f"""
🗞️ <b>News Digest Ready!</b>
━━━━━━━━━━━━━━━━━━━━
📊 Total Articles: {total}
📂 Categories: {", ".join(all_results.keys())}
━━━━━━━━━━━━━━━━━━━━
Neeche har category ki top news aa rahi hai 👇
"""
    send_to_telegram(header)

    # Har category ki pehli news bhejo
    for feed_name, summaries in all_results.items():
        if summaries:
            # Sirf top 2 articles per feed
            for summary in summaries[:2]:
                msg = format_summary_for_telegram(summary, feed_name)
                send_to_telegram(msg)

    # Footer
    send_to_telegram("✅ <b>Digest complete!</b> Agli update 2 ghante mein aayegi. 🔄")
