
from dataclasses import dataclass
import math


@dataclass
class EmergencyFundPlan:
    essential_monthly_expenses: float
    target_months: int
    existing_savings: float
    allocate_existing_savings: bool
    bank_percentage: float
    liquid_fund_percentage: float
    monthly_contribution: float

    def validate(self):

        if self.essential_monthly_expenses <= 0:
            raise ValueError(
                "Essential expenses must be greater than zero."
            )

        if not isinstance(self.target_months, int) or isinstance(
            self.target_months, bool
        ):
            raise ValueError("Target months must be a whole number.")

        if not 3 <= self.target_months <= 6:
            raise ValueError(
                "Choose an emergency fund target of 3 to 6 months."
            )

        if self.existing_savings < 0:
            raise ValueError("Existing savings cannot be negative.")

        if self.monthly_contribution < 0:
            raise ValueError(
                "Monthly contribution cannot be negative."
            )

        if not 0 <= self.bank_percentage <= 100:
            raise ValueError(
                "Bank allocation must be between 0 and 100."
            )

        if not 0 <= self.liquid_fund_percentage <= 100:
            raise ValueError(
                "Liquid fund allocation must be between 0 and 100."
            )

        if round(
            self.bank_percentage + self.liquid_fund_percentage, 2
        ) != 100:
            raise ValueError(
                "Bank and liquid fund allocations must total 100%."
            )

        return True

    def calculate(self):

        self.validate()

        # Total emergency fund target
        target_amount = (
            self.essential_monthly_expenses * self.target_months
        )

        # Count existing savings only with user permission
        allocated_savings = (
            self.existing_savings
            if self.allocate_existing_savings
            else 0
        )

        # Remaining amount needed
        remaining_amount = max(
            0,
            target_amount - allocated_savings
        )

        # Apply the user's chosen split to the remaining amount
        bank_amount = (
            remaining_amount * self.bank_percentage / 100
        )

        liquid_fund_amount = (
            remaining_amount * self.liquid_fund_percentage / 100
        )

        # Calculate estimated completion time
        if remaining_amount == 0:
            months_required = 0

        elif self.monthly_contribution <= 0:
            months_required = None

        else:
            months_required = math.ceil(
                remaining_amount / self.monthly_contribution
            )

        return {
            "target_amount": round(target_amount, 2),
            "allocated_existing_savings": round(
                allocated_savings, 2
            ),
            "remaining_amount": round(
                remaining_amount, 2
            ),
            "monthly_contribution": round(
                self.monthly_contribution, 2
            ),
            "months_required": months_required,
            "bank_percentage": self.bank_percentage,
            "bank_amount": round(bank_amount, 2),
            "liquid_fund_percentage": self.liquid_fund_percentage,
            "liquid_fund_amount": round(
                liquid_fund_amount, 2
            )
        }
