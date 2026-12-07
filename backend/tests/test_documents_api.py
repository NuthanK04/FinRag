import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_list_documents():
    response = client.get("/api/v1/documents")
    assert response.status_code == 200

    data = response.json()
    assert data["total_documents"] == 5
    assert len(data["documents"]) == 5


def test_document_companies():
    response = client.get("/api/v1/documents")
    companies = {item["company"] for item in response.json()["documents"]}

    assert companies == {
        "TCS", "Infosys", "Wipro", "HCLTech", "Tech Mahindra"
    }


def test_document_metadata():
    response = client.get(
        "/api/v1/documents/TCS-annual-report-2024-2025.pdf/metadata"
    )

    assert response.status_code == 200
    data = response.json()
    assert data["company"] == "TCS"
    assert data["financial_year"] == "2024-25"
    assert data["page_count"] == 336
    assert data["size_bytes"] > 0


def test_unknown_document_metadata():
    response = client.get("/api/v1/documents/unknown.pdf/metadata")
    assert response.status_code == 404


def test_unknown_document_pdf():
    response = client.get("/api/v1/documents/unknown.pdf/pdf")
    assert response.status_code == 404


def test_pdf_range_request():
    response = client.get(
        "/api/v1/documents/TCS-annual-report-2024-2025.pdf/pdf",
        headers={"Range": "bytes=0-1023"},
    )

    assert response.status_code == 206
    assert response.headers["content-type"].startswith("application/pdf")
    assert response.headers["content-range"].startswith("bytes 0-1023/")
    assert len(response.content) == 1024
    assert response.content.startswith(b"%PDF")


@pytest.mark.parametrize("filename", [
    ".env",
    "requirements.txt",
    "config.py",
    "secrets.pdf",
])
def test_unregistered_file_access(filename):
    response = client.get(f"/api/v1/documents/{filename}/pdf")
    assert response.status_code == 404
