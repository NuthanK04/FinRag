from decimal import Decimal

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)

BASE_URL = "/api/v1/financial"


def test_financial_health():

    response = client.get(f"{BASE_URL}/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["companies"] == 5
    assert data["verified_records"] >= 184
    assert data["unique_metrics"] >= 23


def test_get_companies():

    response = client.get(f"{BASE_URL}/companies")

    assert response.status_code == 200

    companies = {
        item["company"]
        for item in response.json()
    }

    assert companies == {
        "TCS",
        "Infosys",
        "Wipro",
        "HCLTech",
        "Tech Mahindra"
    }


def test_get_verified_metrics():

    response = client.get(
        f"{BASE_URL}/metrics",
        params={
            "company": "TCS",
            "financial_year": "2024-25"
        }
    )

    assert response.status_code == 200

    records = response.json()

    assert len(records) > 0

    for record in records:

        assert record["verified"] is True
        assert record["company"] == "TCS"
        assert record["currency"] == "INR"
        assert record["page"] > 0
        assert record["source"]


def test_tcs_revenue():

    response = client.get(
        f"{BASE_URL}/metrics",
        params={
            "company": "TCS",
            "financial_year": "2024-25",
            "metric": "revenue"
        }
    )

    assert response.status_code == 200

    records = response.json()

    assert records

    assert all(
        Decimal(record["value"]) == Decimal("255324")
        for record in records
    )


def test_financial_summary():

    response = client.get(
        f"{BASE_URL}/summary",
        params={
            "company": "Infosys",
            "financial_year": "2024-25"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["company"] == "Infosys"
    assert len(data["metrics"]) > 0
    assert len(data["ratios"]) == 8


def test_tech_mahindra_ratios():

    response = client.get(
        f"{BASE_URL}/ratios",
        params={
            "company": "Tech Mahindra",
            "financial_year": "2025-26"
        }
    )

    assert response.status_code == 200

    ratios = {
        item["name"]: item
        for item in response.json()
    }

    assert ratios["net_profit_margin"]["value"] == 8.46
    assert ratios["current_ratio"]["value"] == 1.90
    assert ratios["return_on_equity"]["value"] == 16.61
    assert ratios["return_on_assets"]["value"] == 10.24


def test_missing_financial_inputs():

    response = client.get(
        f"{BASE_URL}/ratios",
        params={
            "company": "Tech Mahindra",
            "financial_year": "2025-26"
        }
    )

    assert response.status_code == 200

    ratios = {
        item["name"]: item
        for item in response.json()
    }

    result = ratios["free_cash_flow"]

    assert result["status"] == "unavailable"
    assert result["value"] is None
    assert result["reason"]


def test_financial_growth():

    response = client.get(
        f"{BASE_URL}/growth",
        params={
            "company": "Tech Mahindra",
            "financial_year": "2025-26"
        }
    )

    assert response.status_code == 200

    growth = {
        item["name"]: item
        for item in response.json()
    }

    assert growth["revenue_growth"]["value"] == 7.22
    assert growth["net_profit_growth"]["value"] == 12.99
    assert growth["total_assets_growth"]["value"] == 10.96
    assert growth["total_equity_growth"]["value"] == 8.22
    assert growth["operating_cash_flow_growth"]["value"] == 6.68


def test_financial_history():

    response = client.get(
        f"{BASE_URL}/history",
        params={
            "company": "HCLTech",
            "metric": "revenue"
        }
    )

    assert response.status_code == 200

    records = response.json()

    assert len(records) == 2

    assert records[0]["financial_year"] == "2024-25"
    assert records[1]["financial_year"] == "2025-26"

    assert Decimal(records[0]["value"]) == Decimal("117055")
    assert Decimal(records[1]["value"]) == Decimal("130144")


def test_company_comparison():

    response = client.post(
        f"{BASE_URL}/compare",
        json={
            "companies": [
                "TCS",
                "Infosys",
                "Wipro",
                "HCLTech",
                "Tech Mahindra"
            ],
            "financial_year": "2024-25",
            "metrics": [
                "revenue",
                "net_profit",
                "eps"
            ]
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["companies"]) == 5
    assert data["warnings"] == []

    for company in data["companies"]:

        assert len(company["metrics"]) == 3

        assert company["financial_year"] == "2024-25"

        for metric in company["metrics"]:
            assert metric["financial_year"] == "2024-25"
            assert metric["verified"] is True


def test_calculation_source_citations():

    response = client.get(
        f"{BASE_URL}/ratios",
        params={
            "company": "TCS",
            "financial_year": "2024-25"
        }
    )

    assert response.status_code == 200

    for ratio in response.json():

        if ratio["status"] == "available":

            assert ratio["sources"]
            assert ratio["formula"]

            for source in ratio["sources"]:

                assert source["page"] > 0
                assert source["source"]
                assert source["currency"] == "INR"


def test_invalid_company():

    response = client.get(
        f"{BASE_URL}/summary",
        params={
            "company": "InvalidCompany",
            "financial_year": "2024-25"
        }
    )

    assert response.status_code == 422


def test_missing_financial_year():

    response = client.get(
        f"{BASE_URL}/summary",
        params={
            "company": "TCS",
            "financial_year": "2020-21"
        }
    )

    assert response.status_code == 404


def test_invalid_financial_year():

    response = client.get(
        f"{BASE_URL}/summary",
        params={
            "company": "TCS",
            "financial_year": "2024-29"
        }
    )

    assert response.status_code == 422


def test_duplicate_companies():

    response = client.post(
        f"{BASE_URL}/compare",
        json={
            "companies": ["TCS", "TCS"],
            "financial_year": "2024-25"
        }
    )

    assert response.status_code == 422


def test_unavailable_statement_type():

    response = client.get(
        f"{BASE_URL}/summary",
        params={
            "company": "TCS",
            "financial_year": "2024-25",
            "statement_type": "standalone"
        }
    )

    assert response.status_code == 404
