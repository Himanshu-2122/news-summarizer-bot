import re


def clean_text(text: str) -> str:
    """Text se garbage hata do"""

    # Multiple spaces/newlines remove
    text = re.sub(r"\s+", " ", text)

    # HTML entities remove
    text = re.sub(r"&[a-zA-Z]+;", " ", text)

    # URLs remove
    text = re.sub(r"http\S+", "", text)

    # Special characters remove (keep punctuation)
    text = re.sub(r"[^\w\s.,!?;:\-\'\"()]", "", text)

    # Strip whitespace
    text = text.strip()

    return text


def is_valid_article(text: str, min_words: int = 50) -> bool:
    """Check karo article readable hai ya nahi"""
    word_count = len(text.split())
    return word_count >= min_words
