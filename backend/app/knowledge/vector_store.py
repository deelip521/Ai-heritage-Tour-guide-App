"""Modular RAG Vector Store supporting Gemini embeddings with local normalized vector fallback."""

from __future__ import annotations

import hashlib
import math
import re
from dataclasses import dataclass
from typing import List, Optional
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.knowledge.chunker import chunk_text
from app.models.knowledge import KnowledgeChunk, KnowledgeDocument

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of",
    "with", "by", "from", "is", "are", "was", "were", "be", "been", "being",
    "this", "that", "these", "those", "it", "its", "as", "about", "into",
    "what", "who", "when", "where", "why", "how", "tell", "me", "explain",
    "can", "you", "please", "built", "place", "monument", "heritage", "india",
}

LOCAL_VECTOR_DIM = 256


@dataclass
class RetrievedChunk:
    chunk_id: int
    document_id: int
    destination_id: Optional[int]
    content: str
    source_name: str
    source_url: str
    score: float


def _tokenize(text: str) -> List[str]:
    tokens = re.findall(r"[a-z0-9]{2,}", (text or "").lower())
    return [t for t in tokens if t not in STOPWORDS]


def _local_hash_embedding(text: str, dim: int = LOCAL_VECTOR_DIM) -> List[float]:
    """Create a deterministic normalized feature-hashed embedding vector for offline/demo retrieval."""
    vec = [0.0] * dim
    tokens = _tokenize(text)
    if not tokens:
        return vec

    # Unigrams + bigrams for better phrase matching
    features = list(tokens) + [f"{tokens[i]}_{tokens[i+1]}" for i in range(len(tokens) - 1)]
    for idx_f, feat in enumerate(features):
        weight = 1.0 if idx_f < len(tokens) else 1.35
        digest = hashlib.blake2b(feat.encode("utf-8"), digest_size=8).digest()
        bucket = int.from_bytes(digest[:4], "little") % dim
        sign = 1.0 if (digest[4] & 1) == 0 else -1.0
        vec[bucket] += sign * weight

    norm = math.sqrt(sum(v * v for v in vec))
    if norm > 0:
        vec = [round(v / norm, 6) for v in vec]
    return vec


def _cosine_similarity(v1: List[float], v2: List[float]) -> float:
    if not v1 or not v2 or len(v1) != len(v2):
        return 0.0
    dot = sum(a * b for a, b in zip(v1, v2))
    n1 = math.sqrt(sum(a * a for a in v1))
    n2 = math.sqrt(sum(b * b for b in v2))
    if n1 == 0 or n2 == 0:
        return 0.0
    return dot / (n1 * n2)


class ModularVectorStore:
    """Modular vector store backed by SQLAlchemy (SQLite/PostgreSQL compatible)."""

    def __init__(self) -> None:
        self.settings = get_settings()

    def _embed_text(self, text: str) -> tuple[List[float], str]:
        if self.settings.gemini_configured:
            try:
                from google import genai

                client = genai.Client(api_key=self.settings.GEMINI_API_KEY)
                res = client.models.embed_content(
                    model=self.settings.GEMINI_EMBEDDING_MODEL,
                    contents=text,
                )
                if res.embeddings and len(res.embeddings) > 0 and res.embeddings[0].values:
                    return list(res.embeddings[0].values), f"gemini:{self.settings.GEMINI_EMBEDDING_MODEL}"
            except Exception:
                # Fall back cleanly to local deterministic vector embeddings
                pass
        return _local_hash_embedding(text), "local-tfidf-hash"

    def index_document(self, db: Session, document: KnowledgeDocument, force_local: bool = False) -> int:
        """Chunk a KnowledgeDocument, compute embeddings, and persist chunks."""
        # Remove old chunks for this document
        db.query(KnowledgeChunk).filter(KnowledgeChunk.document_id == document.id).delete()

        chunks = chunk_text(document.content)
        for idx, chunk_str in enumerate(chunks):
            if force_local:
                embedding, provider = _local_hash_embedding(chunk_str), "local-tfidf-hash"
            else:
                embedding, provider = self._embed_text(chunk_str)

            chunk = KnowledgeChunk(
                document_id=document.id,
                destination_id=document.destination_id,
                chunk_index=idx,
                content=chunk_str,
                embedding=embedding,
                embedding_provider=provider,
                token_count=len(chunk_str.split()),
                source_name=document.source_name,
                source_url=document.source_url,
            )
            db.add(chunk)

        document.chunk_count = len(chunks)
        document.is_indexed = True
        db.commit()
        return len(chunks)

    def retrieve(
        self,
        db: Session,
        query: str,
        destination_id: Optional[int] = None,
        top_k: int = 5,
    ) -> List[RetrievedChunk]:
        """Retrieve top-k relevant knowledge chunks using hybrid vector + lexical scoring."""
        q_tokens = set(_tokenize(query))
        q_local_vec = _local_hash_embedding(query)
        q_gemini_vec: Optional[List[float]] = None

        chunks_query = db.query(KnowledgeChunk)
        all_chunks = chunks_query.all()
        if not all_chunks:
            return []

        scored: List[RetrievedChunk] = []
        for ch in all_chunks:
            # Vector similarity
            vec_score = 0.0
            if ch.embedding_provider.startswith("gemini:") and self.settings.gemini_configured:
                if q_gemini_vec is None:
                    q_gemini_vec, _ = self._embed_text(query)
                if len(q_gemini_vec) == len(ch.embedding):
                    vec_score = _cosine_similarity(q_gemini_vec, ch.embedding)
            elif len(ch.embedding) == LOCAL_VECTOR_DIM:
                vec_score = _cosine_similarity(q_local_vec, ch.embedding)
            else:
                # Cross-provider fallback using local vector on chunk text
                vec_score = _cosine_similarity(q_local_vec, _local_hash_embedding(ch.content))

            # Lexical overlap score
            c_tokens = set(_tokenize(ch.content))
            overlap = len(q_tokens & c_tokens)
            lex_score = overlap / max(1, len(q_tokens)) if q_tokens else 0.0

            # Destination contextual boost when user asks within a monument context
            dest_boost = 0.35 if (destination_id is not None and ch.destination_id == destination_id) else 0.0

            total_score = (0.55 * vec_score) + (0.45 * lex_score) + dest_boost
            if total_score > 0.05 or (destination_id is not None and ch.destination_id == destination_id):
                scored.append(
                    RetrievedChunk(
                        chunk_id=ch.id,
                        document_id=ch.document_id,
                        destination_id=ch.destination_id,
                        content=ch.content,
                        source_name=ch.source_name,
                        source_url=ch.source_url,
                        score=round(total_score, 4),
                    )
                )

        scored.sort(key=lambda x: x.score, reverse=True)
        return scored[:top_k]


vector_store = ModularVectorStore()
