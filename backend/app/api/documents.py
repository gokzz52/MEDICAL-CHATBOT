from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database.session import get_db
from app.models.models import Document
from app.rag.document_processor import DocumentProcessor
from app.rag.embeddings import EmbeddingService
from app.rag.vector_store import VectorStore

router = APIRouter()


@router.post("/upload-document")
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db)):
    filename = Path(file.filename or "").name
    if not filename:
        raise HTTPException(status_code=400, detail="Please choose a document file.")
    if Path(filename).suffix.lower() not in {".pdf", ".docx", ".txt"}:
        raise HTTPException(status_code=400, detail="Only PDF, DOCX, and TXT files are supported.")

    settings = get_settings()
    try:
        settings.data_dir.mkdir(parents=True, exist_ok=True)
        target = settings.data_dir / filename
        target.write_bytes(await file.read())

        record = Document(filename=target.name, status="processing")
        db.add(record)
        db.commit()

        processor = DocumentProcessor()
        chunks = processor.process_file(target)
        if not chunks:
            raise ValueError("The document did not contain readable text.")

        vectors = EmbeddingService().embed([chunk.text for chunk in chunks])
        VectorStore().add(chunks, vectors)

        record.status = "indexed"
        db.commit()
        return {"document_id": record.id, "filename": record.filename, "chunks": len(chunks), "status": record.status}
    except HTTPException:
        raise
    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Upload failed: {exc}") from exc
