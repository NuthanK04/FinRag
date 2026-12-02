class FinancialCalculator:

    @staticmethod
    def safe_divide(numerator: float, denominator: float) -> float:

        if denominator == 0:
            raise ValueError("Denominator cannot be zero")

        return numerator / denominator

    def revenue_growth(
        self,
        current_revenue: float,
        previous_revenue: float
    ) -> float:

        return round(
            self.safe_divide(
                current_revenue - previous_revenue,
                previous_revenue
            ) * 100,
            2
        )

    def net_profit_margin(
        self,
        net_profit: float,
        revenue: float
    ) -> float:

        return round(
            self.safe_divide(net_profit, revenue) * 100,
            2
        )

    def return_on_equity(
        self,
        net_income: float,
        average_equity: float
    ) -> float:

        return round(
            self.safe_divide(net_income, average_equity) * 100,
            2
        )

    def return_on_assets(
        self,
        net_income: float,
        average_assets: float
    ) -> float:

        return round(
            self.safe_divide(net_income, average_assets) * 100,
            2
        )

    def debt_to_equity(
        self,
        total_debt: float,
        shareholders_equity: float
    ) -> float:

        return round(
            self.safe_divide(total_debt, shareholders_equity),
            2
        )

    def current_ratio(
        self,
        current_assets: float,
        current_liabilities: float
    ) -> float:

        return round(
            self.safe_divide(current_assets, current_liabilities),
            2
        )

    def operating_margin(
        self,
        operating_profit: float,
        revenue: float
    ) -> float:

        return round(
            self.safe_divide(operating_profit, revenue) * 100,
            2
        )

    def earnings_per_share(
        self,
        net_income_available_to_common: float,
        weighted_average_shares: float
    ) -> float:

        return round(
            self.safe_divide(
                net_income_available_to_common,
                weighted_average_shares
            ),
            2
        )


financial_calculator = FinancialCalculator()
