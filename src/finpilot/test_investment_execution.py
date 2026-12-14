
from investment_execution import InvestmentExecutionAgent

agent = InvestmentExecutionAgent()

# Test 1: Without user confirmation
print("TEST 1: WITHOUT CONFIRMATION")

result1 = agent.execute(
    scheme_name="Example Large Cap Fund",
    amount=2000,
    investment_type="SIP",
    user_confirmed=False
)

print(result1)


# Test 2: With user confirmation
print("\nTEST 2: WITH CONFIRMATION")

result2 = agent.execute(
    scheme_name="Example Large Cap Fund",
    amount=2000,
    investment_type="SIP",
    user_confirmed=True
)

print(result2)


# Test 3: Transaction history
print("\nTRANSACTION HISTORY")

for transaction in agent.get_transaction_history():
    print(transaction)
