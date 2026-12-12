"""Step 5: FAISS vector index (cosine similarity via normalised inner product)."""
import faiss
import numpy as np


class VectorStore:
    def __init__(self, embeddings: np.ndarray, documents: list[dict]):
        if len(embeddings) != len(documents):
            raise ValueError("Embeddings and documents must have the same length.")
        self.documents = documents
        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings)

    def search(self, query_vec: np.ndarray, k: int):
        k = min(k, self.index.ntotal)
        scores, ids = self.index.search(query_vec.reshape(1, -1), k)
        return [
            {**self.documents[i], "score": float(s)}
            for s, i in zip(scores[0], ids[0])
            if i != -1
        ]
