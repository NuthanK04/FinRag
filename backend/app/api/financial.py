from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from app.models.financial import (
    CompanyName,
    StatementType,
    FinancialMetricResponse,
    FinancialCalculation,
    CompanyFinancialSummary,
    FinancialComparisonRequest,
    FinancialComparisonResponse
)

from app.services.financial_service import financial_service


router = APIRouter(
    prefix="/api/v1/financial",
    tags=["Financial Intelligence"]
)


FinancialYear = Annotated[
    str,
    Query(pattern=r"^20\d{2}-\d{2}$")
]


def validate_year(financial_year):

    try:
        financial_service.previous_year(financial_year)

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        ) from error


def require_data(company, financial_year, statement_type):

    validate_year(financial_year)

    records = financial_service.get_metrics(
        company=company,
        financial_year=financial_year,
        statement_type=statement_type
    )

    if not records:

        raise HTTPException(
            status_code=404,
            detail=(
                f"No verified financial data for "
                f"{company}, {financial_year}, "
                f"{statement_type}"
            )
        )

    return records


@router.get("/health")
def financial_health():

    return financial_service.get_health()


@router.get("/companies")
def get_companies():

    return financial_service.get_companies()


@router.get(
    "/metrics",
    response_model=list[FinancialMetricResponse]
)
def get_metrics(
    company: CompanyName | None = None,
    financial_year: FinancialYear | None = None,
    metric: str | None = None,
    statement_type: StatementType = "consolidated"
):

    if financial_year:
        validate_year(financial_year)

    records = financial_service.get_metrics(
        company=company,
        financial_year=financial_year,
        metric=metric,
        statement_type=statement_type
    )

    return records


@router.get(
    "/summary",
    response_model=CompanyFinancialSummary
)
def get_summary(
    company: CompanyName,
    financial_year: FinancialYear,
    statement_type: StatementType = "consolidated"
):

    require_data(
        company,
        financial_year,
        statement_type
    )

    return financial_service.get_summary(
        company=company,
        financial_year=financial_year,
        statement_type=statement_type
    )


@router.get(
    "/ratios",
    response_model=list[FinancialCalculation]
)
def get_ratios(
    company: CompanyName,
    financial_year: FinancialYear,
    statement_type: StatementType = "consolidated"
):

    require_data(
        company,
        financial_year,
        statement_type
    )

    return financial_service.get_ratios(
        company=company,
        financial_year=financial_year,
        statement_type=statement_type
    )


@router.get(
    "/growth",
    response_model=list[FinancialCalculation]
)
def get_growth(
    company: CompanyName,
    financial_year: FinancialYear,
    statement_type: StatementType = "consolidated"
):

    require_data(
        company,
        financial_year,
        statement_type
    )

    return financial_service.get_growth(
        company=company,
        financial_year=financial_year,
        statement_type=statement_type
    )


@router.get(
    "/history",
    response_model=list[FinancialMetricResponse]
)
def get_history(
    company: CompanyName,
    metric: str,
    statement_type: StatementType = "consolidated"
):

    records = financial_service.get_history(
        company=company,
        metric=metric,
        statement_type=statement_type
    )

    if not records:

        raise HTTPException(
            status_code=404,
            detail="No verified historical data found"
        )

    return records


@router.post(
    "/compare",
    response_model=FinancialComparisonResponse
)
def compare_companies(
    request: FinancialComparisonRequest
):

    validate_year(request.financial_year)

    try:

        return financial_service.compare_companies(
            request
        )

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        ) from error
