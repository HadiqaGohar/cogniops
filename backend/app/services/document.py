from sqlalchemy.orm import Session
from fastapi import UploadFile, HTTPException
from fastapi.responses import JSONResponse
from .document_service import DocumentService
from ..models import Document, DocumentChunk
from ..schemas import DocumentUploadResponse, DocumentListResponse, DocumentAnswer
import os
import PyPDF2
import docx2txt
import pytesseract
from PIL import Image
from io import BytesIO


document_service = DocumentService()


async def upload_document_service(file: UploadFile, user_id: int, db: Session):
    try:
        content = await file.read()
        filename = file.filename
        file_type = filename.split('.')[-1].lower()
        file_size = len(content)

        if file_type == "pdf":
            text_content = PyPDF2.PdfReader(BytesIO(content)).extract_text()
        elif file_type in ["txt", "text"]:
            text_content = content.decode('utf-8')
        elif file_type == "docx":
            text_content = docx2txt.process(BytesIO(content))
        elif file_type in ["jpg", "jpeg", "png", "bmp", "tiff"]:
            image = Image.open(BytesIO(content))
            text_content = pytesseract.image_to_string(image)
        else:
            raise HTTPException(status_code=400, detail="Unsupported file type")

        document = Document(
            user_id=user_id,
            filename=filename,
            content=text_content,
            file_type=file_type,
            file_size=file_size
        )
        db.add(document)
        db.commit()
        db.refresh(document)

        chunks = document_service.split_document(text_content)
        for chunk_index, chunk_content in enumerate(chunks):
            document_chunk = DocumentChunk(
                document_id=document.id,
                chunk_index=chunk_index,
                content=chunk_content
            )
            db.add(document_chunk)

        db.commit()

        return DocumentUploadResponse(
            id=document.id,
            filename=document.filename,
            file_type=document.file_type,
            file_size=document.file_size,
            created_at=document.created_at
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading document: {str(e)}")


def list_documents_service(user_id: int, db: Session):
    documents = db.query(Document).filter(Document.user_id == user_id).order_by(Document.created_at.desc()).all()

    return [
        DocumentListResponse(
            id=doc.id,
            filename=doc.filename,
            file_type=doc.file_type,
            file_size=doc.file_size,
            created_at=doc.created_at
        )
        for doc in documents
    ]


def answer_question_service(question: DocumentQuestion, user_id: int, db: Session):
    document = db.query(Document).filter(Document.id == question.document_id, Document.user_id == user_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found or access denied")

    chunks = db.query(DocumentChunk).filter(DocumentChunk.document_id == question.document_id).all()
    context = "\n".join([chunk.content for chunk in chunks[:5]])  # Use first 5 chunks as context

    answer = document_service.answer_question(context, question.question)

    return DocumentAnswer(answer=answer, sources=[f"Document Chunk {i+1}" for i in range(min(5, len(chunks)))])