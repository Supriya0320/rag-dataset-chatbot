"""Step 4: Sentence Transformers embeddings with on-disk caching."""
import hashlib
import os

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
CACHE_DIR = ".cache"


class Embedder:
    def __init__(self, model_name: str = MODEL_NAME):
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name

    def encode(self, texts: list[str]) -> np.ndarray:
        # Normalised vectors -> inner product == cosine similarity
        vecs = self.model.encode(
            texts, convert_to_numpy=True, normalize_embeddings=True, show_progress_bar=False
        )
        return vecs.astype("float32")

    def encode_documents(self, texts: list[str]) -> np.ndarray:
        """Embed dataset documents once and reuse them from the cache afterwards."""
        os.makedirs(CACHE_DIR, exist_ok=True)
        key = hashlib.md5((self.model_name + "||".join(texts)).encode()).hexdigest()
        path = os.path.join(CACHE_DIR, f"emb_{key}.npy")
        if os.path.exists(path):
            return np.load(path)
        vecs = self.encode(texts)
        np.save(path, vecs)
        return vecs
