import re


def slugify(text):
    """Turn a title into a URL slug: its words joined by single dashes."""
    words = [w.lower() for w in re.findall(r"[A-Za-z0-9]+", text)]
    return "-".join(words)
