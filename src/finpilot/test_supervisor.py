
from supervisor import get_next_agent


# TEST 1: New user
new_user = {
    "profile_complete": False
}

print("TEST 1: NEW USER")
print(get_next_agent(new_user))


# TEST 2: Profile complete, emergency fund pending
emergency_pending = {
    "profile_complete": True,
    "emergency_fund_complete": False
}

print("\nTEST 2: EMERGENCY FUND PENDING")
print(get_next_agent(emergency_pending))


# TEST 3: Emergency fund complete, risk assessment pending
risk_pending = {
    "profile_complete": True,
    "emergency_fund_complete": True,
    "risk_assessment_complete": False
}

print("\nTEST 3: RISK ASSESSMENT PENDING")
print(get_next_agent(risk_pending))


# TEST 4: All steps completed
completed = {
    "profile_complete": True,
    "emergency_fund_complete": True,
    "risk_assessment_complete": True,
    "portfolio_plan_complete": True,
    "funds_researched": True,
    "investment_confirmed": True,
    "sip_monitoring_started": True
}

print("\nTEST 4: ALL STEPS COMPLETED")
print(get_next_agent(completed))
