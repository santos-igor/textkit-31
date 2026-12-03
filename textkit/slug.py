import re


def slugify(text):
    """Turn a title into a URL slug: its words joined by single dashes."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words)
