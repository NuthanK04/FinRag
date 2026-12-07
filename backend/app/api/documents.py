from pathlib import Path

import pymupdf
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.rag.document_registry import DATASET_PATH, DOCUMENTS


router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Annual Reports"]
)


def resolve_document(filename: str):
    document = next(
        (item for item in DOCUMENTS if item["filename"] == filename),
        None
    )

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not registered"
        )

    root = DATASET_PATH.resolve()
    path = (root / document["filename"]).resolve()

    if not path.is_relative_to(root) or not path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document file not available"
        )

    return document, path


def document_metadata(document: dict, path: Path):
    with pymupdf.open(str(path)) as pdf:
        page_count = pdf.page_count

    return {
        "company": document["company"],
        "financial_year": document["financial_year"],
        "filename": document["filename"],
        "page_count": page_count,
        "size_bytes": path.stat().st_size,
        "document_type": "annual_report"
    }


@router.get("")
def list_documents():
    results = []

    for document in DOCUMENTS:
        _, path = resolve_document(document["filename"])
        results.append(document_metadata(document, path))

    return {
        "total_documents": len(results),
        "documents": results
    }


@router.get("/{filename}/metadata")
def get_document_metadata(filename: str):
    document, path = resolve_document(filename)
    return document_metadata(document, path)


@router.get("/{filename}/pdf")
def get_document_pdf(filename: str):
    document, path = resolve_document(filename)

    return FileResponse(
        path=str(path),
        media_type="application/pdf",
        filename=document["filename"],
        content_disposition_type="inline"
    )
