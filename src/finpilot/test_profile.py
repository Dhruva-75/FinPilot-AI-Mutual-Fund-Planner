
from financial_profile import FinancialProfile

profile = FinancialProfile(
    monthly_income=30000,
    monthly_expenses=18000,
    essential_monthly_expenses=15000,
    existing_savings=5000,
    has_emergency_fund=False
)

print("Financial Profile Summary")
print("-------------------------")

summary = profile.get_summary()

for key, value in summary.items():
    print(f"{key}: {value}")
