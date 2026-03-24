from config import GROQ_API_KEY, GROQ_MODEL
from groq import Groq
from rich.console import Console

console = Console()
client = Groq(api_key=GROQ_API_KEY)


def summarize_article(title: str, text: str) -> dict:
    """Ek article ki Hinglish summary banao"""

    # ✅ Hinglish prompt
    prompt = f"""You are a news summarizer. Summarize the article in simple Hinglish
(mix of Hindi and English — like how Indians text each other).
Keep it conversational, easy to understand.

Provide:
1. 2-3 sentence Hinglish summary
2. 3 key bullet points (Hinglish mein)
3. Category tag (Technology/Politics/Business/Science/Sports/World)
4. Sentiment (Positive/Negative/Neutral)

Article Title: {title}

Article Text:
{text[:2000]}

Respond in EXACTLY this format:
SUMMARY: <2-3 sentence Hinglish summary>
KEYPOINTS:
- <point 1 in Hinglish>
- <point 2 in Hinglish>
- <point 3 in Hinglish>
CATEGORY: <category>
SENTIMENT: <sentiment>"""

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
            max_tokens=400,
        )

        raw = response.choices[0].message.content
        return parse_groq_response(raw, title)

    except Exception as e:
        console.print(f"[red]✗ Groq error for '{title}': {e}[/red]")
        return None


def parse_groq_response(raw: str, title: str) -> dict:
    result = {
        "title": title,
        "summary": "",
        "keypoints": "",
        "category": "",
        "sentiment": "",
    }

    lines = raw.strip().split("\n")
    keypoints = []
    collecting_points = False

    for line in lines:
        line = line.strip()
        if line.startswith("SUMMARY:"):
            result["summary"] = line.replace("SUMMARY:", "").strip()
        elif line.startswith("KEYPOINTS:"):
            collecting_points = True
        elif collecting_points and line.startswith("-"):
            keypoints.append(line)
        elif line.startswith("CATEGORY:"):
            collecting_points = False
            result["category"] = line.replace("CATEGORY:", "").strip()
        elif line.startswith("SENTIMENT:"):
            result["sentiment"] = line.replace("SENTIMENT:", "").strip()

    result["keypoints"] = "\n".join(keypoints)
    return result


def summarize_all(articles: list[dict]) -> list[dict]:
    results = []
    for i, article in enumerate(articles, 1):
        console.print(
            f"  [cyan]Summarizing {i}/{len(articles)}:[/cyan] {article['title'][:60]}..."
        )
        summary = summarize_article(article["title"], article["full_text"])
        if summary:
            summary["link"] = article["link"]
            summary["published"] = article["published"]
            results.append(summary)
    return results
