from app.config import get_settings
from app.rag.document_processor import Chunk


class Reranker:
    def __init__(self) -> None:
        self.settings = get_settings()
        self._model = None

    @property
    def model(self):
        if self._model is None:
            try:
                from sentence_transformers import CrossEncoder

                self._model = CrossEncoder(self.settings.reranker_model)
            except Exception:
                self._model = False
        return self._model

    def rerank(self, query: str, chunks: list[tuple[Chunk, float]]) -> list[tuple[Chunk, float]]:
        if not chunks:
            return []
        model = self.model
        if model:
            pairs = [(query, chunk.text) for chunk, _ in chunks]
            scores = model.predict(pairs).tolist()
            ranked = [(chunk, float(score)) for (chunk, _), score in zip(chunks, scores)]
        else:
            query_terms = set(query.lower().split())
            ranked = []
            for chunk, score in chunks:
                overlap = len(query_terms.intersection(chunk.text.lower().split()))
                ranked.append((chunk, score + overlap * 0.05))
        return sorted(ranked, key=lambda item: item[1], reverse=True)[: self.settings.rerank_top_n]

