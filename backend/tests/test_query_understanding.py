import pytest
from app.rag.query_understanding import query_understanding


@pytest.mark.parametrize("question,company", [
    ("What is TCS revenue?", "TCS"),
    ("Explain Infosys profitability", "Infosys"),
    ("What is Wipro net profit?", "Wipro"),
    ("Analyze HCLTech revenue", "HCLTech"),
    ("Show Tech Mahindra revenue", "Tech Mahindra"),
])
def test_company_detection(question, company):
    result = query_understanding.analyze(question)
    assert company in result["companies"]


def test_multiple_companies():
    result = query_understanding.analyze(
        "Compare TCS and Infosys revenue"
    )
    assert set(result["companies"]) == {"TCS", "Infosys"}


@pytest.mark.parametrize("question,metric", [
    ("What is TCS revenue?", "revenue"),
    ("What is Infosys net profit?", "net_profit"),
    ("Show Wipro EPS", "eps"),
    ("What is TCS dividend?", "dividend"),
    ("What is Infosys ROE?", "roe"),
])
def test_metric_detection(question, metric):
    result = query_understanding.analyze(question)
    assert metric in result["metrics"]


def test_financial_year_detection():
    result = query_understanding.analyze(
        "What was TCS revenue in FY 2024-25?"
    )
    assert "2024-25" in result["financial_years"]


def test_short_financial_year():
    result = query_understanding.analyze(
        "What was TCS revenue in FY25?"
    )
    assert "2024-25" in result["financial_years"]


def test_comparison_intent():
    result = query_understanding.analyze(
        "Compare TCS and Infosys revenue"
    )
    assert result["intent"] == "comparison"


def test_risk_intent():
    result = query_understanding.analyze(
        "What are the business risks faced by TCS?"
    )
    assert result["intent"] == "risk_analysis"


def test_unknown_company():
    result = query_understanding.analyze(
        "What is the revenue of an unknown company?"
    )
    assert result["companies"] == []


def test_standalone_statement():
    result = query_understanding.analyze(
        "Show TCS standalone revenue"
    )
    assert result["statement_type"] == "standalone"


def test_consolidated_statement():
    result = query_understanding.analyze(
        "Show TCS consolidated revenue"
    )
    assert result["statement_type"] == "consolidated"
