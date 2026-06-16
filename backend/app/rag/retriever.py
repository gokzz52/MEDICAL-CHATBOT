import math
from collections import Counter

from app.config import get_settings
from app.rag.document_processor import Chunk
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore


class HybridRetriever:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.embeddings = EmbeddingService()
        self.store = VectorStore()

    def retrieve(self, query: str) -> list[tuple[Chunk, float]]:
        query_embedding = self.embeddings.embed([query])[0]
        semantic = self.store.search(query_embedding, self.settings.retrieval_k)
        lexical = self._bm25(query, self.store.chunks, self.settings.retrieval_k)
        merged: dict[str, tuple[Chunk, float]] = {}
        for chunk, score in semantic:
            merged[chunk.id] = (chunk, score * 0.7)
        for chunk, score in lexical:
            existing = merged.get(chunk.id, (chunk, 0.0))[1]
            merged[chunk.id] = (chunk, existing + score * 0.3)
        return sorted(merged.values(), key=lambda item: item[1], reverse=True)[: self.settings.retrieval_k]

    def _bm25(self, query: str, chunks: list[Chunk], k: int) -> list[tuple[Chunk, float]]:
        terms = query.lower().split()
        if not terms or not chunks:
            return []
        docs = [chunk.text.lower().split() for chunk in chunks]
        avgdl = sum(len(doc) for doc in docs) / len(docs)
        df = Counter(term for term in set(terms) for doc in docs if term in doc)
        scored: list[tuple[Chunk, float]] = []
        for chunk, doc in zip(chunks, docs):
            counts = Counter(doc)
            score = 0.0
            for term in terms:
                if counts[term] == 0:
                    continue
                idf = math.log(1 + (len(docs) - df[term] + 0.5) / (df[term] + 0.5))
                denom = counts[term] + 1.5 * (1 - 0.75 + 0.75 * len(doc) / avgdl)
                score += idf * (counts[term] * 2.5) / denom
            scored.append((chunk, score))
        return sorted(scored, key=lambda item: item[1], reverse=True)[:k]

