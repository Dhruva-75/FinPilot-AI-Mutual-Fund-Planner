
from financial_profile import FinancialProfile
from emergency_fund import EmergencyFundPlan
from risk_assessment import RiskAssessment
from portfolio_planning import PortfolioPlanner
from fund_research import FundResearchAgent
from investment_execution import InvestmentExecutionAgent
from sip_monitoring import SIP, SIPMonitoringAgent
from pathlib import Path
from database import (
    save_financial_profile,
    save_emergency_fund_plan,
    save_risk_assessment,
    save_portfolio_plan,
    save_simulated_transaction,
    save_sip_record,
    get_simulated_transactions,
    get_sip_records
)


class FinPilotOrchestrator:

    def __init__(self):
        self.profile = None
        self.profile_id = None

        self.emergency_plan = None
        self.emergency_plan_id = None

        self.risk_result = None
        self.risk_assessment_id = None

        self.portfolio_planner = None
        self.portfolio_plan = None
        self.portfolio_plan_id = None

        self.fund_agent = FundResearchAgent()
        csv_path = Path(__file__).resolve().parents[2] / "verified_funds.csv"
        self.fund_agent.load_funds_from_csv(csv_path)
        
        self.execution_agent = InvestmentExecutionAgent()
        self.sip_agent = SIPMonitoringAgent()

        self.emergency_fund_completed = False
        self.workflow_history = []

    def _record(self, agent, status):
        self.workflow_history.append({
            "agent": agent,
            "status": status
        })

    # 1. Financial Profiling
    def create_financial_profile(
        self,
        monthly_income,
        monthly_expenses,
        essential_expenses,
        existing_savings,
        has_emergency_fund
    ):
        self.profile = FinancialProfile(
            monthly_income=monthly_income,
            monthly_expenses=monthly_expenses,
            essential_monthly_expenses=essential_expenses,
            existing_savings=existing_savings,
            has_emergency_fund=has_emergency_fund
        )

        result = self.profile.get_summary()

        self.profile_id = save_financial_profile(result)
        result["profile_id"] = self.profile_id

        self.emergency_fund_completed = has_emergency_fund

        self._record("Financial Profiling Agent", "Completed")

        return result

    # 2. Emergency Fund Planning
    def create_emergency_fund_plan(
        self,
        target_months=6,
        allocate_existing_savings=False,
        bank_percentage=40,
        liquid_fund_percentage=60,
        monthly_contribution=None
    ):
        if self.profile is None:
            raise ValueError("Complete financial profiling first.")

        if self.emergency_fund_completed:
            raise ValueError("Emergency fund is already marked complete.")

        if self.profile_id is None:
            raise ValueError("Financial profile must be saved first.")

        if monthly_contribution is None:
            monthly_contribution = self.profile.monthly_surplus

        self.emergency_plan = EmergencyFundPlan(
            essential_monthly_expenses=(
                self.profile.essential_monthly_expenses
            ),
            target_months=target_months,
            existing_savings=self.profile.existing_savings,
            allocate_existing_savings=allocate_existing_savings,
            bank_percentage=bank_percentage,
            liquid_fund_percentage=liquid_fund_percentage,
            monthly_contribution=monthly_contribution
        )

        result = self.emergency_plan.calculate()

        self.emergency_plan_id = save_emergency_fund_plan(
            self.profile_id,
            result
        )

        result["emergency_plan_id"] = self.emergency_plan_id

        self._record(
            "Emergency Fund Agent",
            "Plan Generated and Saved"
        )

        return result

    
    # 3. Emergency Fund Completion
    def confirm_emergency_fund_completed(self, accumulated_amount):
        if self.profile is None:
            raise ValueError("Complete financial profiling first.")

        if self.profile.has_emergency_fund:
            return {
                "status": "Already Completed",
                "message": "Emergency fund was already marked complete."
            }

        if self.emergency_plan is None:
            raise ValueError("Create an emergency fund plan first.")

        if accumulated_amount < 0:
            raise ValueError("Accumulated amount cannot be negative.")

        target_amount = self.emergency_plan.calculate()["target_amount"]

        if accumulated_amount < target_amount:
            return {
                "status": "Pending",
                "target_amount": target_amount,
                "accumulated_amount": accumulated_amount,
                "remaining_amount": round(
                    target_amount - accumulated_amount, 2
                ),
                "message": "Emergency fund target has not been reached."
            }

        self.emergency_fund_completed = True

        self._record(
            "Emergency Fund Agent",
            "User Confirmed Actual Completion"
        )

        return {
            "status": "Completed",
            "target_amount": target_amount,
            "accumulated_amount": accumulated_amount,
            "message": "Emergency fund target has been reached."
        }



    # 4. Risk Assessment
    def assess_risk(self, risk_preference, custom_allocation=None):
        if not self.emergency_fund_completed:
            raise ValueError(
                "Complete your emergency fund before risk assessment."
            )

        assessment = RiskAssessment(
            risk_preference=risk_preference,
            custom_allocation=custom_allocation
        )

        self.risk_result = assessment.assess()

        self.risk_assessment_id = save_risk_assessment(
            self.profile_id,
            self.risk_result
        )

        self.risk_result["risk_assessment_id"] = (
            self.risk_assessment_id
        )

        self._record("Risk Assessment Agent", "Completed and Saved")

        return self.risk_result

    # 5. Portfolio Planning
    def create_portfolio_plan(self):
        if self.profile is None or self.risk_result is None:
            raise ValueError(
                "Complete financial profiling and risk assessment first."
            )

        self.portfolio_planner = PortfolioPlanner(
            monthly_income=self.profile.monthly_income,
            monthly_expenses=self.profile.monthly_expenses,
            emergency_fund_completed=self.emergency_fund_completed,
            monthly_emergency_contribution=0,
            allocation=self.risk_result["allocation"]
        )

        self.portfolio_plan = self.portfolio_planner.create_plan()

        if self.portfolio_plan["status"] == "Portfolio Ready":
            self.portfolio_plan_id = save_portfolio_plan(
                self.profile_id,
                self.portfolio_plan
            )

            self.portfolio_plan["portfolio_plan_id"] = (
                self.portfolio_plan_id
            )

        self._record("Portfolio Planning Agent", "Completed and Saved")

        return self.portfolio_plan

    # 6. Fund Research
    def add_verified_fund(self, fund):
        fund.validate()
        self.fund_agent.add_fund(fund)

    def research_funds(self):
        if self.portfolio_plan is None:
            raise ValueError("Create a portfolio plan first.")

        if self.portfolio_plan["status"] != "Portfolio Ready":
            raise ValueError("Portfolio is not ready.")

        category_names = {
            "large_cap": "Large Cap",
            "mid_cap": "Mid Cap",
            "small_cap": "Small Cap",
            "debt_hybrid": "Debt/Hybrid"
        }

        results = {}

        for category, percentage in self.risk_result["allocation"].items():
            if percentage > 0:
                results[category] = (
                    self.fund_agent.get_funds_by_category(
                        category_names[category]
                    )
                )

        self._record("Fund Research Agent", "Research Completed")

        return results

    # 7. Simulated Investment
    def simulate_investment(
        self,
        scheme_name,
        amount,
        investment_type="SIP",
        user_confirmed=False
    ):
        if self.portfolio_plan is None:
            raise ValueError("Create a portfolio plan first.")

        known_funds = self.fund_agent.get_all_funds()

        if not any(
            fund["scheme_name"] == scheme_name
            for fund in known_funds
        ):
            raise ValueError("Selected scheme is not in the fund list.")

        if amount > self.portfolio_plan["monthly_investment_budget"]:
            raise ValueError("Amount exceeds monthly investment budget.")

        result = self.execution_agent.execute(
            scheme_name=scheme_name,
            amount=amount,
            investment_type=investment_type,
            user_confirmed=user_confirmed
        )

        if result.get("status") == "SIMULATED SUCCESS":
            database_id = save_simulated_transaction(result)
            result["database_id"] = database_id

        self._record(
            "Investment Execution Agent",
            result.get("status", "Simulated")
        )

        return result

    # 8. SIP Monitoring
    def start_sip_monitoring(
        self,
        scheme_name,
        monthly_amount,
        duration_months,
        expected_annual_return
    ):
        confirmed_sip = any(
            transaction.scheme_name == scheme_name
            and transaction.investment_type == "SIP"
            and transaction.status == "SIMULATED SUCCESS"
            for transaction in self.execution_agent.transactions
        )

        if not confirmed_sip:
            raise ValueError(
                "A confirmed simulated SIP transaction is required first."
            )

        sip = SIP(
            scheme_name=scheme_name,
            monthly_amount=monthly_amount,
            duration_months=duration_months,
            expected_annual_return=expected_annual_return
        )

        self.sip_agent.add_sip(sip)

        self.sip_record_id = save_sip_record({
            "scheme_name": scheme_name,
            "monthly_amount": monthly_amount,
            "duration_months": duration_months,
            "expected_annual_return": expected_annual_return
        })

        result = self.sip_agent.calculate_sip(sip)
        result["sip_record_id"] = self.sip_record_id

        self._record("SIP Monitoring Agent", "Started and Saved")

        return result

    # 9. Workflow History
    def get_workflow_history(self):
        return self.workflow_history

    def get_transaction_history(self):
        return get_simulated_transactions()

    def get_sip_history(self):
        return get_sip_records()
    
    
    def start_category_sips(self, selections, duration_months):
        if self.portfolio_plan is None:
            raise ValueError("Create a portfolio plan first.")

        if not self.emergency_fund_completed:
            raise ValueError("Complete your emergency fund first.")

        if not selections:
            raise ValueError("Select at least one mutual fund.")

        if duration_months <= 0:
            raise ValueError("Duration must be greater than zero.")

        budget = self.portfolio_plan["monthly_investment_budget"]

        total_amount = sum(
            float(item["amount"]) for item in selections
        )

        if abs(total_amount - budget) > 0.01:
            raise ValueError(
                "Selected SIP amounts must equal your monthly investment budget."
            )

        funds = self.fund_agent.get_all_funds()
        selected_names = set()

        # Illustrative annual return assumptions by fund category.
        rates_by_category = {
            "Large Cap": 10.0,
            "Index - Nifty Next 50 (user's Large Cap group)": 10.0,
            "Mid Cap": 11.0,
            "Small Cap": 12.0,
            "Hybrid - Balanced Advantage": 8.0,
            "Hybrid - Aggressive Hybrid": 9.0,
            "Hybrid - Conservative Hybrid": 7.0
        }

        validated_selections = []

        # Validate all selections before creating transactions.
        for item in selections:
            scheme_name = item["scheme_name"]
            amount = float(item["amount"])

            if scheme_name in selected_names:
                raise ValueError(
                    f"Fund selected more than once: {scheme_name}"
                )

            if amount <= 0:
                raise ValueError("Every SIP amount must be positive.")

            matching_fund = next(
                (
                    fund for fund in funds
                    if fund["scheme_name"] == scheme_name
                ),
                None
            )

            if matching_fund is None:
                raise ValueError(
                    f"Fund not found: {scheme_name}"
                )

            category = matching_fund["category"]

            if category not in rates_by_category:
                raise ValueError(
                    f"No assumed return configured for category: {category}"
                )

            selected_names.add(scheme_name)

            validated_selections.append({
                "scheme_name": scheme_name,
                "amount": amount,
                "category": category,
                "expected_annual_return": rates_by_category[category]
            })

        results = []

        for item in validated_selections:
            transaction = self.simulate_investment(
                scheme_name=item["scheme_name"],
                amount=item["amount"],
                investment_type="SIP",
                user_confirmed=True
            )

            sip_result = self.start_sip_monitoring(
                scheme_name=item["scheme_name"],
                monthly_amount=item["amount"],
                duration_months=duration_months,
                expected_annual_return=item["expected_annual_return"]
            )

            results.append({
                "category": item["category"],
                "assumed_annual_return": item["expected_annual_return"],
                "transaction": transaction,
                "sip": sip_result
            })

        return results
