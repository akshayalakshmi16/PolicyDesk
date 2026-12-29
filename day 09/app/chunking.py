"""Markdown section splitting and overlapping word-window chunking."""


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Split Markdown on '## ' headings into (title, body) pairs."""
    sections: list[tuple[str, list[str]]] = [("Overview", [])]
    for line in markdown.splitlines():
        if line.startswith("## "):
            sections.append((line[3:].strip(), []))
        elif not line.startswith("# "):
            sections[-1][1].append(line)
    return [
        (title, " ".join(" ".join(body).split()))
        for title, body in sections
        if " ".join(body).strip()
    ]


def split_words(text: str, max_words: int = 120, overlap: int = 20) -> list[str]:
    """Slice text into word windows that overlap by `overlap` words."""
    if overlap >= max_words:
        raise ValueError("overlap must be smaller than max_words")
    words = text.split()
    pieces = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start : start + max_words]))
        if start + max_words >= len(words):
            break
        start += max_words - overlap
    return pieces


def chunk_document(markdown: str, max_words: int = 120) -> list[tuple[str, str]]:
    """Split a Markdown document into (section_title, chunk_text) pairs."""
    return [
        (title, piece)
        for title, body in split_sections(markdown)
        for piece in split_words(body, max_words)
    ]
