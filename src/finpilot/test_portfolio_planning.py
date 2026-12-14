
from portfolio_planning import PortfolioPlanner

planner = PortfolioPlanner(
    monthly_income=30000,
    monthly_expenses=18000,
    emergency_fund_completed=True,
    monthly_emergency_contribution=0,
    allocation={
        "large_cap": 40,
        "mid_cap": 30,
        "small_cap": 30,
        "debt_hybrid": 0
    }
)

result = planner.create_plan()

print("FINPILOT PORTFOLIO PLAN")
print("-----------------------")

for key, value in result.items():
    print(f"{key}: {value}")
