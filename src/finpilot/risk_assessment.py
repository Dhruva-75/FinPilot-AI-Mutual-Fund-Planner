
from dataclasses import dataclass


RISK_PROFILES = {
    "Conservative": {
        "large_cap": 35,
        "mid_cap": 15,
        "small_cap": 0,
        "debt_hybrid": 50
    },
    "Moderate": {
        "large_cap": 40,
        "mid_cap": 30,
        "small_cap": 30,
        "debt_hybrid": 0
    },
    "High Risk": {
        "large_cap": 25,
        "mid_cap": 25,
        "small_cap": 50,
        "debt_hybrid": 0
    }
}


@dataclass
class RiskAssessment:
    risk_preference: str
    custom_allocation: dict = None

    def assess(self):
        if self.risk_preference == "Custom Plan":
            if self.custom_allocation is None:
                raise ValueError("Custom allocation is required.")

            allocation = self.custom_allocation.copy()

        elif self.risk_preference in RISK_PROFILES:
            allocation = RISK_PROFILES[self.risk_preference].copy()

        else:
            raise ValueError("Invalid risk preference.")

        required_categories = {
            "large_cap",
            "mid_cap",
            "small_cap",
            "debt_hybrid"
        }

        if set(allocation.keys()) != required_categories:
            raise ValueError(
                "Allocation must include large_cap, mid_cap, "
                "small_cap and debt_hybrid."
            )

        for category, percentage in allocation.items():
            if not isinstance(percentage, (int, float)):
                raise ValueError(f"{category} must be a number.")

            if not 0 <= percentage <= 100:
                raise ValueError(
                    f"{category} must be between 0 and 100."
                )

        total = sum(allocation.values())

        if abs(total - 100) > 0.000001:
            raise ValueError(
                f"Allocation must total 100%. Current total: {total}%"
            )

        return {
            "risk_preference": self.risk_preference,
            "allocation": allocation,
            "total_allocation": total
        }
