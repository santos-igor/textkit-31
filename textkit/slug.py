import re


def slugify(text):
    """Turn a title into a lowercase URL slug: words joined by single dashes."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(word.lower() for word in words)
