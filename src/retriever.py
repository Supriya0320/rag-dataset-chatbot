"""Step 6: top-k retrieval with a similarity threshold."""
from .embeddings import Embedder
from .vector_store import VectorStore


class Retriever:
    def __init__(self, embedder: Embedder, store: VectorStore):
        self.embedder = embedder
        self.store = store

    def retrieve(self, query: str, k: int = 3, threshold: float = 0.35):
        """Return (relevant_hits, all_hits). Hits below the threshold are dropped."""
        qvec = self.embedder.encode([query])[0]
        hits = self.store.search(qvec, k)
        relevant = [h for h in hits if h["score"] >= threshold]
        return relevant, hits
