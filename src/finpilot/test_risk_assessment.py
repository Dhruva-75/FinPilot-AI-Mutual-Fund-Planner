
from risk_assessment import RiskAssessment

# Test 1: Conservative profile
conservative = RiskAssessment(
    risk_preference="Conservative"
)

print("CONSERVATIVE PLAN")
print(conservative.assess())


# Test 2: Custom profile
custom = RiskAssessment(
    risk_preference="Custom Plan",
    custom_allocation={
        "large_cap": 30,
        "mid_cap": 25,
        "small_cap": 25,
        "debt_hybrid": 20
    }
)

print("\nCUSTOM PLAN")
print(custom.assess())


# Test 3: Invalid allocation
try:
    invalid = RiskAssessment(
        risk_preference="Custom Plan",
        custom_allocation={
            "large_cap": 40,
            "mid_cap": 30,
            "small_cap": 20,
            "debt_hybrid": 20
        }
    )

    print(invalid.assess())

except ValueError as error:
    print("\nINVALID PLAN CHECK")
    print(error)
