import math
import pickle

from app.config import get_settings
from app.rag.document_processor import Chunk


class VectorStore:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.path = self.settings.vectorstore_dir / "chunks.pkl"
        self.index_path = self.settings.vectorstore_dir / "faiss.index"
        self.chunks: list[Chunk] = []
        self.embeddings: list[list[float]] = []
        self.index = None
        self.load()

    def load(self) -> None:
        if self.path.exists():
            with self.path.open("rb") as file:
                self.chunks, self.embeddings = pickle.load(file)
        self.index = self._load_faiss_index()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("wb") as file:
            pickle.dump((self.chunks, self.embeddings), file)
        self._save_faiss_index()

    def add(self, chunks: list[Chunk], embeddings: list[list[float]]) -> None:
        self.chunks.extend(chunks)
        self.embeddings.extend(embeddings)
        self.index = self._build_faiss_index()
        self.save()

    def search(self, query_embedding: list[float], k: int) -> list[tuple[Chunk, float]]:
        if self.index is not None and self.chunks:
            try:
                import numpy as np

                query = np.array([query_embedding], dtype="float32")
                scores, indices = self.index.search(query, min(k, len(self.chunks)))
                return [(self.chunks[int(index)], float(score)) for score, index in zip(scores[0], indices[0]) if index >= 0]
            except Exception:
                pass
        scored = [(chunk, self._cosine(query_embedding, emb)) for chunk, emb in zip(self.chunks, self.embeddings)]
        return sorted(scored, key=lambda item: item[1], reverse=True)[:k]

    def _cosine(self, a: list[float], b: list[float]) -> float:
        if not a or not b:
            return 0.0
        dot = sum(x * y for x, y in zip(a, b))
        denom = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
        return dot / denom if denom else 0.0

    def _build_faiss_index(self):
        if not self.embeddings:
            return None
        try:
            import faiss
            import numpy as np

            matrix = np.array(self.embeddings, dtype="float32")
            index = faiss.IndexFlatIP(matrix.shape[1])
            index.add(matrix)
            return index
        except Exception:
            return None

    def _load_faiss_index(self):
        if not self.index_path.exists():
            return self._build_faiss_index()
        try:
            import faiss

            return faiss.read_index(str(self.index_path))
        except Exception:
            return self._build_faiss_index()

    def _save_faiss_index(self) -> None:
        if self.index is None:
            return
        try:
            import faiss

            faiss.write_index(self.index, str(self.index_path))
        except Exception:
            pass
