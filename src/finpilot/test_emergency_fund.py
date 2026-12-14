
from emergency_fund import EmergencyFundPlan

plan = EmergencyFundPlan(
    essential_monthly_expenses=15000,
    target_months=6,
    existing_savings=5000,
    allocate_existing_savings=True,
    bank_percentage=40,
    liquid_fund_percentage=60,
    monthly_contribution=12000
)

result = plan.calculate()

print("EMERGENCY FUND PLAN")
print("-------------------")

for key, value in result.items():
    print(f"{key}: {value}")
