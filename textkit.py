"""A tiny text-utilities module, built one stacked layer at a time."""


def normalize(text: str) -> str:
    """Collapse whitespace runs to single spaces, strip the ends, and lowercase."""
    return " ".join(text.split()).lower()
