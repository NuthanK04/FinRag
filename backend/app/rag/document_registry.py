from pathlib import Path


DATASET_PATH = (
    Path(__file__).resolve().parents[3]
    / "datasets"
    / "raw"
)


DOCUMENTS = [
    {
        "company": "TCS",
        "financial_year": "2024-25",
        "filename": "TCS-annual-report-2024-2025.pdf"
    },
    {
        "company": "Wipro",
        "financial_year": "2024-25",
        "filename": "Wipro-Annual-report-2024-2025.pdf"
    },
    {
        "company": "Infosys",
        "financial_year": "2024-25",
        "filename": "Infosys-annual-report-2024-2025.pdf"
    },
    {
        "company": "HCLTech",
        "financial_year": "2025-26",
        "filename": "HCL-Annual-Report-2025-2026.pdf"
    },
    {
        "company": "Tech Mahindra",
        "financial_year": "2025-26",
        "filename": "TechMahindra-annual-report-2025-2026.pdf"
    }
]
