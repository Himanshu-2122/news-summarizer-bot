import os  # ✅ ADD THIS
from datetime import datetime

import pandas as pd
from rich.console import Console
from rich.table import Table

console = Console()


def display_results(summaries: list[dict], category: str):
    """Terminal mein pretty table dikhao"""

    table = Table(title=f"📰 {category} News Summaries", show_lines=True, style="bold")

    table.add_column("Title", style="cyan", max_width=35)
    table.add_column("Summary", style="white", max_width=50)
    table.add_column("Category", style="magenta", width=12)
    table.add_column("Sentiment", style="green", width=10)

    for s in summaries:
        sentiment_color = {
            "Positive": "[green]Positive ✓[/green]",
            "Negative": "[red]Negative ✗[/red]",
            "Neutral": "[yellow]Neutral ~[/yellow]",
        }.get(s["sentiment"], s["sentiment"])

        table.add_row(
            s["title"][:80],
            s["summary"][:150],
            s["category"],
            s["sentiment"],
        )

    console.print(table)


def save_to_excel(all_results: dict, output_file: str):
    """Saare results Excel mein save karo"""

    # ✅ FIX 1: Ensure directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    rows = []
    for feed_category, summaries in all_results.items():
        for s in summaries:
            rows.append(
                {
                    "Feed Category": feed_category,
                    "Title": s.get("title", ""),
                    "Summary": s.get("summary", ""),
                    "Key Points": s.get("keypoints", ""),
                    "AI Category": s.get("category", ""),
                    "Sentiment": s.get("sentiment", ""),
                    "Link": s.get("link", ""),
                    "Published": s.get("published", ""),
                    "Processed At": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }
            )

    # ✅ FIX 2: Handle empty data (VERY IMPORTANT)
    if not rows:
        console.print("[bold yellow]⚠️ No data to save[/bold yellow]")
        return

    df = pd.DataFrame(rows)

    df.to_excel(output_file, index=False)

    console.print(
        f"\n[bold green]✓ Saved {len(rows)} summaries → {output_file}[/bold green]"
    )
