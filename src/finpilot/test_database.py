
from database import (
    initialize_database,
    save_financial_profile,
    get_financial_profiles
)

# Create database and tables
initialize_database()

# Sample test profile
test_profile = {
    "monthly_income": 30000,
    "monthly_expenses": 18000,
    "essential_monthly_expenses": 15000,
    "existing_savings": 5000,
    "has_emergency_fund": False
}

# Save profile
profile_id = save_financial_profile(test_profile)

print("\nProfile saved successfully!")
print("Profile ID:", profile_id)

# Retrieve saved profiles
print("\nSAVED FINANCIAL PROFILES")

profiles = get_financial_profiles()

for profile in profiles:
    print(profile)
