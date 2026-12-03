import re


def slugify(text):
    """Turn a title into a lowercase URL slug with words joined by dashes."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    return "-".join(words).lower()
