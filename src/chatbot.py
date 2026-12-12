"""Step 8: ties retrieval + grounded generation together."""
from .data_loader import load_dataset
from .embeddings import Embedder
from .llm import FALLBACK, LLMError, generate_answer
from .preprocessing import build_documents
from .retriever import Retriever
from .vector_store import VectorStore


class RAGChatbot:
    def __init__(self, dataset_path: str):
        df = load_dataset(dataset_path)
        self.documents = build_documents(df)
        embedder = Embedder()
        vectors = embedder.encode_documents([d["text"] for d in self.documents])
        self.retriever = Retriever(embedder, VectorStore(vectors, self.documents))

    def ask(self, question: str, k: int = 3, threshold: float = 0.35) -> dict:
        relevant, all_hits = self.retriever.retrieve(question, k, threshold)

        # Guard 1: nothing relevant retrieved -> never call the LLM
        if not relevant:
            return {"answer": FALLBACK, "sources": [], "retrieved": all_hits, "grounded": False}

        # Guard 2: LLM is instructed to use only this context
        try:
            answer = generate_answer(question, relevant)
        except LLMError as e:
            return {"answer": str(e), "sources": relevant, "retrieved": all_hits,
                    "grounded": False, "error": True}

        refused = FALLBACK.lower().rstrip(".") in answer.lower()
        return {
            "answer": FALLBACK if refused else answer,
            "sources": [] if refused else relevant,
            "retrieved": all_hits,
            "grounded": not refused,
        }
