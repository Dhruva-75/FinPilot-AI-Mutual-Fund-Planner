
from dataclasses import dataclass


@dataclass
class PortfolioPlanner:
    monthly_income: float
    monthly_expenses: float
    emergency_fund_completed: bool
    monthly_emergency_contribution: float
    allocation: dict

    def create_plan(self):
        if self.monthly_income <= 0:
            raise ValueError("Monthly income must be greater than zero.")

        if self.monthly_expenses < 0:
            raise ValueError("Monthly expenses cannot be negative.")

        if self.monthly_emergency_contribution < 0:
            raise ValueError(
                "Emergency fund contribution cannot be negative."
            )

        surplus = self.monthly_income - self.monthly_expenses

        if surplus <= 0:
            raise ValueError(
                "No monthly surplus available for financial planning."
            )

        if not self.emergency_fund_completed:
            return {
                "status": "Emergency Fund Pending",
                "monthly_surplus": surplus,
                "investment_budget": 0,
                "message": (
                    "Complete your emergency fund before starting "
                    "mutual fund investments."
                )
            }

        if self.monthly_emergency_contribution > surplus:
            raise ValueError(
                "Emergency fund contribution cannot exceed monthly surplus."
            )

        investment_budget = (
            surplus - self.monthly_emergency_contribution
        )

        if investment_budget <= 0:
            return {
                "status": "No Investment Budget",
                "monthly_surplus": surplus,
                "investment_budget": 0,
                "message": "No surplus remains for investments."
            }

        required_categories = {
            "large_cap",
            "mid_cap",
            "small_cap",
            "debt_hybrid"
        }

        if set(self.allocation.keys()) != required_categories:
            raise ValueError("Invalid allocation categories.")

        for percentage in self.allocation.values():
            if not isinstance(percentage, (int, float)):
                raise ValueError("Allocation percentages must be numbers.")

            if not 0 <= percentage <= 100:
                raise ValueError("Allocation must be between 0 and 100.")

        if abs(sum(self.allocation.values()) - 100) > 0.000001:
            raise ValueError("Portfolio allocation must total 100%.")

        category_amounts = {
            category: round(
                investment_budget * percentage / 100, 2
            )
            for category, percentage in self.allocation.items()
        }

        return {
            "status": "Portfolio Ready",
            "monthly_surplus": round(surplus, 2),
            "emergency_fund_contribution": round(
                self.monthly_emergency_contribution, 2
            ),
            "monthly_investment_budget": round(investment_budget, 2),
            "allocation": self.allocation,
            "monthly_category_amounts": category_amounts
        }
