"""Small Protocol interfaces (ports) for AI model and embedding adapters."""

from typing import Protocol

from app.domain import Completion


class ChatModel(Protocol):
    """Port for chat completion providers."""

    name: str

    def complete(self, system: str, user: str) -> Completion: ...


class Embedder(Protocol):
    """Port for text embedding providers."""

    name: str
    min_similarity: float

    def embed(self, texts: list[str], kind: str) -> list[list[float]]:
        """Generate vectors for 'query' or 'document' texts."""
        ...
