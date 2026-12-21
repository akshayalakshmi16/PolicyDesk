"""Hybrid retrieval combining BM25 keyword ranking and vector similarity via RRF."""

import math
from collections import Counter

from app.domain import Chunk, Hit
from app.embeddings import cosine
from app.text import tokens

K1, B = 1.5, 0.75
RRF_K = 60


def bm25_scores(query: list[str], documents: list[list[str]]) -> list[float]:
    """Score tokenised documents with BM25; rare query terms get higher IDF weight."""
    if not documents:
        return []
    average = sum(len(d) for d in documents) / len(documents)
    found_in = Counter(word for d in documents for word in set(d))
    scores = []
    for document in documents:
        counts = Counter(document)
        score = 0.0
        for word in set(query):
            if not counts[word]:
                continue
            rarity = math.log(
                1 + (len(documents) - found_in[word] + 0.5) / (found_in[word] + 0.5)
            )
            length = 1 - B + B * len(document) / average
            score += rarity * counts[word] * (K1 + 1) / (counts[word] + K1 * length)
        scores.append(score)
    return scores


def reciprocal_rank_fusion(rankings: list[list[int]], k: int = RRF_K) -> dict[int, float]:
    """Fuse ranked index lists using 1 / (k + rank) so incompatible scales stay aligned."""
    fused: dict[int, float] = {}
    for ranking in rankings:
        for position, item in enumerate(ranking, start=1):
            fused[item] = fused.get(item, 0.0) + 1 / (k + position)
    return fused


def search(
    question: str,
    query_vector: list[float],
    chunks: list[Chunk],
    min_similarity: float,
    limit: int = 3,
) -> list[Hit]:
    """Rank chunks with BM25 + cosine RRF, returning [] when nothing clears the gate."""
    query = tokens(question)
    if not query or not chunks:
        return []
    documents = [tokens(f"{c.doc_title} {c.section} {c.text}") for c in chunks]
    keyword = bm25_scores(query, documents)
    similar = [cosine(query_vector, c.embedding) for c in chunks]
    order = range(len(chunks))
    fused = reciprocal_rank_fusion(
        [
            sorted((i for i in order if keyword[i] > 0), key=lambda i: -keyword[i]),
            sorted(order, key=lambda i: -similar[i])[:20],
        ]
    )
    needed = min(2, len(set(query)))
    hits = []
    for index in sorted(fused, key=lambda i: (-fused[i], i)):
        overlap = len(set(query) & set(documents[index]))
        # Relevance gate: a chunk passes only if it shares enough distinct query tokens
        # (`needed`, capped at 2) OR its vector cosine similarity meets `min_similarity`.
        # Unrelated queries fail both checks and return [] so no LLM call is made.
        if overlap >= needed or similar[index] >= min_similarity:
            hits.append(Hit(chunks[index], fused[index], overlap, similar[index]))
        if len(hits) == limit:
            break
    return hits
