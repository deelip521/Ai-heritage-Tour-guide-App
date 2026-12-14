"""Document chunking utilities for the RAG knowledge pipeline."""

import re
from typing import List


def chunk_text(text: str, max_chars: int = 750, overlap_chars: int = 120) -> List[str]:
    """Split a long historical document into overlapping, semantically coherent chunks."""
    cleaned = re.sub(r"\s+", " ", (text or "").strip())
    if not cleaned:
        return []
    if len(cleaned) <= max_chars:
        return [cleaned]

    sentences = re.split(r"(?<=[.!?])\s+", cleaned)
    chunks: List[str] = []
    current = ""

    for sentence in sentences:
        if not sentence:
            continue
        if len(current) + len(sentence) + 1 <= max_chars:
            current = f"{current} {sentence}".strip() if current else sentence
        else:
            if current:
                chunks.append(current)
                tail = current[-overlap_chars:].strip()
                # Align tail to a word boundary
                if " " in tail:
                    tail = tail[tail.find(" ") + 1 :]
                current = f"{tail} {sentence}".strip() if tail else sentence
            else:
                # Very long single sentence fallback
                for idx in range(0, len(sentence), max_chars - overlap_chars):
                    chunks.append(sentence[idx : idx + max_chars].strip())
                current = ""

    if current:
        chunks.append(current)

    return [c for c in chunks if c]
