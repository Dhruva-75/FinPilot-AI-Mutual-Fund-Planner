
from database import get_connection

tables = [
    "financial_profiles",
    "emergency_fund_plans",
    "risk_assessments",
    "portfolio_plans",
    "simulated_transactions",
    "sip_records"
]

with get_connection() as connection:

    print("\nFINPILOT DATABASE VERIFICATION")
    print("=" * 45)

    for table in tables:

        row = connection.execute(
            f"SELECT * FROM {table} ORDER BY id DESC LIMIT 1"
        ).fetchone()

        print(f"\n{table.upper()}")

        if row:
            print(dict(row))
        else:
            print("No records found.")

    print("\n" + "=" * 45)
    print("DATABASE VERIFICATION FINISHED")
