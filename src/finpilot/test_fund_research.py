
from fund_research import MutualFund, FundResearchAgent


# TEST DATA ONLY — NOT A REAL MUTUAL FUND
test_fund = MutualFund(
    scheme_name="TEST FUND - Large Cap",
    amc="TEST AMC",
    category="Large Cap",
    return_1_year=12.5,
    return_3_year=14.2,
    return_5_year=13.8,
    expense_ratio=0.5,
    aum_crore=1000,
    riskometer="Very High",
    minimum_sip=500,
    as_of_date="2026-11-09",
    source="TEST DATA - NOT VERIFIED"
)

agent = FundResearchAgent()

agent.add_fund(test_fund)

print("FUND RESEARCH TEST")
print("------------------")

print("\nAll funds:")
print(agent.get_all_funds())

print("\nLarge Cap funds:")
print(agent.get_funds_by_category("Large Cap"))
