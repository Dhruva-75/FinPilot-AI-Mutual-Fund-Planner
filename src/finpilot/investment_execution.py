
from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class SimulatedTransaction:
    transaction_id: str
    scheme_name: str
    investment_amount: float
    investment_type: str
    transaction_date: str
    status: str


@dataclass
class InvestmentExecutionAgent:
    transactions: list = field(default_factory=list)

    def execute(self, scheme_name, amount, investment_type="SIP",
                 user_confirmed=False):

        if not scheme_name.strip():
            raise ValueError("Mutual fund scheme name is required.")

        if amount <= 0:
            raise ValueError("Investment amount must be greater than zero.")

        if investment_type not in {"SIP", "One-time"}:
            raise ValueError("Investment type must be SIP or One-time.")

        if not user_confirmed:
            return {
                "status": "Pending Confirmation",
                "message": "Please confirm before simulating investment."
            }

        transaction = SimulatedTransaction(
            transaction_id=f"FIN-{uuid4().hex[:10].upper()}",
            scheme_name=scheme_name,
            investment_amount=round(amount, 2),
            investment_type=investment_type,
            transaction_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            status="SIMULATED SUCCESS"
        )

        self.transactions.append(transaction)

        return {
            "transaction_id": transaction.transaction_id,
            "scheme_name": transaction.scheme_name,
            "investment_amount": transaction.investment_amount,
            "investment_type": transaction.investment_type,
            "transaction_date": transaction.transaction_date,
            "status": transaction.status,
            "message": "This is a simulated transaction. No real money was invested."
        }

    def get_transaction_history(self):
        return [
            transaction.__dict__.copy()
            for transaction in self.transactions
        ]
