
from sip_monitoring import SIP, SIPMonitoringAgent

agent = SIPMonitoringAgent()

sip1 = SIP(
    scheme_name="Example Large Cap Fund",
    monthly_amount=2000,
    duration_months=60,
    expected_annual_return=12
)

sip2 = SIP(
    scheme_name="Example Mid Cap Fund",
    monthly_amount=1000,
    duration_months=60,
    expected_annual_return=14
)

agent.add_sip(sip1)
agent.add_sip(sip2)

print("SIP REPORTS")
print("-----------")

for report in agent.get_all_reports():
    print(report)

print("\nPORTFOLIO SUMMARY")
print("-----------------")

print(agent.get_portfolio_summary())
