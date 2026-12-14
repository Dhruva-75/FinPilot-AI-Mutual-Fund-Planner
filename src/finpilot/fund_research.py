
import csv
from pathlib import Path
from dataclasses import dataclass
from typing import Optional


@dataclass
class MutualFund:
    scheme_name: str
    amc: str
    category: str

    return_1_year: Optional[float]
    return_3_year: Optional[float]
    return_5_year: Optional[float]

    expense_ratio: float
    aum_crore: float
    riskometer: str
    minimum_sip: float

    as_of_date: str
    source: str

    def validate(self):
        if not self.scheme_name.strip():
            raise ValueError("Scheme name is required.")

        if not self.amc.strip():
            raise ValueError("AMC name is required.")

        if not self.category.strip():
            raise ValueError("Fund category is required.")

        if self.expense_ratio < 0:
            raise ValueError("Expense ratio cannot be negative.")

        if self.aum_crore < 0:
            raise ValueError("AUM cannot be negative.")

        if self.minimum_sip is not None and self.minimum_sip < 0:
            raise ValueError("Minimum SIP cannot be negative.")

        valid_risk_levels = {
            "Low",
            "Moderately Low",
            "Moderate",
            "Moderately High",
            "High",
            "Very High"
        }

        if self.riskometer and self.riskometer not in valid_risk_levels:
            raise ValueError("Invalid riskometer value.")

        for period, value in {
            "1-year": self.return_1_year,
            "3-year": self.return_3_year,
            "5-year": self.return_5_year
        }.items():
            if value is not None and not isinstance(value, (int, float)):
                raise ValueError(
                    f"{period} return must be numeric or None."
                )

        if not self.as_of_date.strip():
            raise ValueError("Data date is required.")

        if not self.source.strip():
            raise ValueError("Data source is required.")

        return True

    def get_details(self):
        self.validate()

        return {
            "scheme_name": self.scheme_name,
            "amc": self.amc,
            "category": self.category,
            "return_1_year": self.return_1_year,
            "return_3_year": self.return_3_year,
            "return_5_year": self.return_5_year,
            "expense_ratio": self.expense_ratio,
            "aum_crore": self.aum_crore,
            "riskometer": self.riskometer,
            "minimum_sip": self.minimum_sip,
            "as_of_date": self.as_of_date,
            "source": self.source
        }


class FundResearchAgent:

    def __init__(self, funds=None):
        self.funds = funds or []

    # Load fund records from CSV
    def load_funds_from_csv(self, csv_path):

        csv_path = Path(csv_path)

        if not csv_path.exists():
            raise FileNotFoundError(
                f"Fund data file not found: {csv_path}"
            )

        loaded_count = 0

        def optional_float(value):
            if value is None or not value.strip():
                return None
            return float(value)

        with open(
            csv_path,
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                if not row.get("scheme_name"):
                    continue

                fund = MutualFund(
                    scheme_name=row["scheme_name"].strip(),
                    amc=row["amc"].strip(),
                    category=row["category"].strip(),

                    return_1_year=optional_float(
                        row.get("return_1_year")
                    ),
                    return_3_year=optional_float(
                        row.get("return_3_year")
                    ),
                    return_5_year=optional_float(
                        row.get("return_5_year")
                    ),

                    expense_ratio=float(row["expense_ratio"]),
                    aum_crore=float(row["aum_crore"]),
                    riskometer=row["riskometer"].strip(),
                    minimum_sip=float(row["minimum_sip"]) if row["minimum_sip"].strip() else None,

                    as_of_date=row["as_of_date"].strip(),
                    source=row["source"].strip()
                )

                self.add_fund(fund)
                loaded_count += 1

        return loaded_count

    # Add a fund
    def add_fund(self, fund):
        fund.validate()
        self.funds.append(fund)

    # Get funds by category
    def get_funds_by_category(self, category):
        return [
            fund.get_details()
            for fund in self.funds
            if fund.category.lower() == category.lower()
        ]

    # Get all funds
    def get_all_funds(self):
        return [
            fund.get_details()
            for fund in self.funds
        ]
