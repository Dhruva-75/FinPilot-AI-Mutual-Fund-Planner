
from dataclasses import dataclass


@dataclass
class FinancialProfile:
    monthly_income: float
    monthly_expenses: float
    essential_monthly_expenses: float
    existing_savings: float
    has_emergency_fund: bool

    @property
    def monthly_surplus(self):
        return self.monthly_income - self.monthly_expenses

    def validate(self):
        if self.monthly_income <= 0:
            raise ValueError("Monthly income must be greater than zero.")

        if self.monthly_expenses < 0:
            raise ValueError("Monthly expenses cannot be negative.")

        if self.essential_monthly_expenses < 0:
            raise ValueError("Essential expenses cannot be negative.")

        if self.essential_monthly_expenses > self.monthly_expenses:
            raise ValueError(
                "Essential expenses cannot exceed total monthly expenses."
            )

        if self.existing_savings < 0:
            raise ValueError("Existing savings cannot be negative.")

        return True

    def get_summary(self):
        self.validate()

        return {
            "monthly_income": self.monthly_income,
            "monthly_expenses": self.monthly_expenses,
            "essential_monthly_expenses": self.essential_monthly_expenses,
            "monthly_surplus": self.monthly_surplus,
            "existing_savings": self.existing_savings,
            "has_emergency_fund": self.has_emergency_fund,
        }
