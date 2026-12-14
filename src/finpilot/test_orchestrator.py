
from agent_orchestrator import FinPilotOrchestrator
from fund_research import MutualFund

app = FinPilotOrchestrator()


# 1. FINANCIAL PROFILING
print("\n1. FINANCIAL PROFILING")

profile = app.create_financial_profile(
    monthly_income=30000,
    monthly_expenses=18000,
    essential_expenses=15000,
    existing_savings=5000,
    has_emergency_fund=False
)

print(profile)


# 2. EMERGENCY FUND PLANNING
print("\n2. EMERGENCY FUND PLANNING")

emergency = app.create_emergency_fund_plan(
    target_months=6,
    allocate_existing_savings=True,
    bank_percentage=40,
    liquid_fund_percentage=60,
    monthly_contribution=12000
)

print(emergency)


# Simulate the user confirming that the emergency
# fund has subsequently been completed.
print("\n3. EMERGENCY FUND COMPLETION CONFIRMATION")

print(app.confirm_emergency_fund_completed(
    accumulated_amount=90000
))


# 4. RISK ASSESSMENT
print("\n4. RISK ASSESSMENT")

risk = app.assess_risk("Moderate")
print(risk)


# 5. PORTFOLIO PLANNING
print("\n5. PORTFOLIO PLANNING")

portfolio = app.create_portfolio_plan()
print(portfolio)


# 6. FUND RESEARCH
print("\n6. FUND RESEARCH")

# FICTIONAL TEST DATA ONLY.
# Never use this record as a real recommendation.
test_fund = MutualFund(
    scheme_name="TEST Large Cap Fund",
    amc="TEST AMC",
    category="Large Cap",
    return_1_year=12.0,
    return_3_year=14.0,
    return_5_year=13.0,
    expense_ratio=0.5,
    aum_crore=1000,
    riskometer="Very High",
    minimum_sip=500,
    as_of_date="2026-11-09",
    source="TEST DATA - NOT VERIFIED"
)

app.add_verified_fund(test_fund)

funds = app.research_funds()
print(funds)


# 7. SIMULATED INVESTMENT
print("\n7. SIMULATED INVESTMENT")

investment = app.simulate_investment(
    scheme_name="TEST Large Cap Fund",
    amount=4800,
    investment_type="SIP",
    user_confirmed=True
)

print(investment)


# 8. SIP MONITORING
print("\n8. SIP MONITORING")

sip_report = app.start_sip_monitoring(
    scheme_name="TEST Large Cap Fund",
    monthly_amount=4800,
    duration_months=60,
    expected_annual_return=12
)

print(sip_report)


# WORKFLOW HISTORY
print("\n9. WORKFLOW HISTORY")

for step in app.get_workflow_history():
    print(step)
