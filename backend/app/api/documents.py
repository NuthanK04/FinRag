import json
import httpx
import pymupdf

from pathlib import Path
from urllib.parse import quote
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse, StreamingResponse
from starlette.background import BackgroundTask

from app.core.config import settings
from app.rag.document_registry import DATASET_PATH, DOCUMENTS

router = APIRouter(
    prefix="/api/v1/documents",
    tags=["Annual Reports"]
)

MANIFEST = json.loads(
    (Path(__file__).resolve().parents[1] /
     "rag/document_manifest.json").read_text()
)

def find_document(filename):
    document = next(
        (d for d in DOCUMENTS if d["filename"] == filename),
        None
    )
    if document is None:
        raise HTTPException(404, "Document not registered")
    return document

def resolve_document(filename):
    document = find_document(filename)
    root = DATASET_PATH.resolve()
    path = (root / filename).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise HTTPException(404, "Document file not available")
    return document, path

def document_metadata(document, path):
    with pymupdf.open(str(path)) as pdf:
        page_count = pdf.page_count
    return {
        **document,
        "page_count": page_count,
        "size_bytes": path.stat().st_size,
        "document_type": "annual_report"
    }

def get_metadata(filename):
    find_document(filename)
    if settings.SUPABASE_URL:
        item = next(
            (d for d in MANIFEST if d["filename"] == filename),
            None
        )
        if item is None:
            raise HTTPException(404, "Document metadata unavailable")
        return {k: v for k, v in item.items() if k != "sha256"}
    document, path = resolve_document(filename)
    return document_metadata(document, path)

@router.get("")
def list_documents():
    results = [get_metadata(d["filename"]) for d in DOCUMENTS]
    return {
        "total_documents": len(results),
        "documents": results
    }

@router.get("/{filename}/metadata")
def get_document_metadata(filename: str):
    return get_metadata(filename)

@router.get("/{filename}/pdf")
async def get_document_pdf(filename: str, request: Request):
    find_document(filename)

    if not settings.SUPABASE_URL:
        document, path = resolve_document(filename)
        return FileResponse(
            path=str(path),
            media_type="application/pdf",
            filename=filename,
            content_disposition_type="inline"
        )

    if not settings.SUPABASE_SECRET_KEY:
        raise HTTPException(503, "Storage unavailable")

    url = (
        settings.SUPABASE_URL.rstrip("/")
        + "/storage/v1/object/authenticated/"
        + quote(settings.SUPABASE_BUCKET, safe="")
        + "/" + quote(filename, safe="")
    )

    headers = {"apikey": settings.SUPABASE_SECRET_KEY}

    for name in ("range", "if-range"):
        if name in request.headers:
            headers[name] = request.headers[name]

    client = httpx.AsyncClient(timeout=120)

    try:
        upstream = await client.send(
            client.build_request("GET", url, headers=headers),
            stream=True
        )
    except httpx.HTTPError:
        await client.aclose()
        raise HTTPException(502, "Storage connection failed")

    if upstream.status_code not in (200, 206, 416):
        await upstream.aclose()
        await client.aclose()
        raise HTTPException(502, "PDF unavailable from storage")

    response_headers = {
        name: upstream.headers[name]
        for name in (
            "content-length", "content-range",
            "accept-ranges", "etag", "last-modified"
        )
        if name in upstream.headers
    }

    response_headers["Content-Disposition"] = (
        "inline; filename=" + filename
    )
    response_headers["X-Content-Type-Options"] = "nosniff"
    response_headers["Cache-Control"] = "private, no-store"

    async def cleanup():
        await upstream.aclose()
        await client.aclose()

    async def stream():
        try:
            async for chunk in upstream.aiter_raw():
                yield chunk
        finally:
            await cleanup()

    return StreamingResponse(
        stream(),
        status_code=upstream.status_code,
        media_type="application/pdf",
        headers=response_headers,
        background=BackgroundTask(cleanup)
    )
