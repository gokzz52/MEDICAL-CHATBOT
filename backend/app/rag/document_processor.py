from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

from app.config import get_settings


@dataclass
class Chunk:
    id: str
    text: str
    source: str


class DocumentProcessor:
    def __init__(self) -> None:
        self.settings = get_settings()

    def load_text(self, path: Path) -> str:
        suffix = path.suffix.lower()
        if suffix == ".txt":
            return path.read_text(encoding="utf-8", errors="ignore")
        if suffix == ".pdf":
            try:
                from pypdf import PdfReader

                reader = PdfReader(str(path))
                return "\n".join(page.extract_text() or "" for page in reader.pages)
            except Exception as exc:
                raise ValueError("Install pypdf to ingest PDF documents.") from exc
        if suffix == ".docx":
            try:
                from docx import Document

                doc = Document(str(path))
                return "\n".join(p.text for p in doc.paragraphs)
            except Exception as exc:
                raise ValueError("Install python-docx to ingest DOCX documents.") from exc
        raise ValueError(f"Unsupported document type: {suffix}")

    def clean_text(self, text: str) -> str:
        return " ".join(text.replace("\x00", " ").split())

    def split(self, text: str, source: str) -> list[Chunk]:
        clean = self.clean_text(text)
        size = self.settings.chunk_size
        overlap = self.settings.chunk_overlap
        chunks: list[Chunk] = []
        start = 0
        while start < len(clean):
            piece = clean[start : start + size].strip()
            if piece:
                chunks.append(Chunk(id=str(uuid4()), text=piece, source=source))
            start += max(size - overlap, 1)
        return chunks

    def process_file(self, path: Path) -> list[Chunk]:
        return self.split(self.load_text(path), path.name)

