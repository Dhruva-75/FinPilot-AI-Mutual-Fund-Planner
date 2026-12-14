
import sys
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# Locate the backend modules
PROJECT_ROOT = Path(__file__).resolve().parent
BACKEND_PATH = PROJECT_ROOT / "src" / "finpilot"

sys.path.insert(0, str(BACKEND_PATH))

from agent_orchestrator import FinPilotOrchestrator
from database import initialize_database


# Initialize application
st.set_page_config(
    page_title="FinPilot AI",
    page_icon="📈",
    layout="wide"
)

initialize_database()

if "finpilot" not in st.session_state:
    st.session_state.finpilot = FinPilotOrchestrator()

app = st.session_state.finpilot


# Header
st.title("📈 FinPilot AI")
st.subheader("Your Intelligent Mutual Fund Investment Planner")

st.write(
    "Plan your finances, build an emergency reserve, "
    "and prepare for disciplined mutual fund investing."
)

st.divider()


# Progress
st.header("Your Financial Planning Journey")

st.markdown("""
1. Financial Profile
2. Emergency Fund
3. Risk Assessment
4. Portfolio Planning
5. Mutual Fund Research
6. Simulated Investment
7. SIP Monitoring
""")

st.divider()


# STEP 1: FINANCIAL PROFILE
st.header("1. Financial Profile")

if app.profile is None:

    with st.form("financial_profile_form"):

        monthly_income = st.number_input(
            "Monthly income (₹)",
            min_value=1.0,
            value=30000.0,
            step=1000.0
        )

        monthly_expenses = st.number_input(
            "Total monthly expenses (₹)",
            min_value=0.0,
            value=18000.0,
            step=500.0
        )

        essential_expenses = st.number_input(
            "Essential monthly expenses (₹)",
            min_value=0.0,
            value=15000.0,
            step=500.0
        )

        existing_savings = st.number_input(
            "Existing savings (₹)",
            min_value=0.0,
            value=5000.0,
            step=500.0
        )

        has_emergency_fund = st.checkbox(
            "I already have a sufficient emergency fund"
        )

        submitted = st.form_submit_button(
            "Save Financial Profile",
            type="primary"
        )

        if submitted:

            try:
                result = app.create_financial_profile(
                    monthly_income=monthly_income,
                    monthly_expenses=monthly_expenses,
                    essential_expenses=essential_expenses,
                    existing_savings=existing_savings,
                    has_emergency_fund=has_emergency_fund
                )

                st.success("Financial profile saved successfully!")

                st.rerun()

            except Exception as e:
                st.error(str(e))

else:

    st.success("Financial profile completed.")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Monthly Income",
        f"₹{app.profile.monthly_income:,.0f}"
    )

    col2.metric(
        "Monthly Expenses",
        f"₹{app.profile.monthly_expenses:,.0f}"
    )

    col3.metric(
        "Monthly Surplus",
        f"₹{app.profile.monthly_surplus:,.0f}"
    )


st.divider()


# STEP 2: EMERGENCY FUND
st.header("2. Emergency Fund Planning")

if app.profile is not None:

    
    if app.emergency_fund_completed:

        st.success("Emergency Fund Successfully Completed!")

        if app.emergency_plan is not None:
            plan = app.emergency_plan.calculate()

            st.subheader("Emergency Fund Summary")

            col1, col2 = st.columns(2)

            col1.metric(
                "Emergency Fund Target",
                f"₹{plan['target_amount']:,.0f}"
            )

            col2.metric(
                "Remaining Amount",
                "₹0"
            )

            st.write("Your planned emergency fund allocation:")

            col1, col2 = st.columns(2)

            col1.metric(
                "Bank / Sweep-in FD",
                f"₹{plan['bank_amount']:,.0f}"
            )

            col2.metric(
                "Liquid Mutual Funds",
                f"₹{plan['liquid_fund_amount']:,.0f}"
            )

            st.success(
                "You can now proceed to Risk Assessment."
            )


    else:

        if app.emergency_plan is None:

            st.info(
                "Build your emergency fund before starting "
                "mutual fund investments."
            )

            with st.form("emergency_fund_form"):

                target_months = st.selectbox(
                    "Emergency fund target",
                    options=[3, 4, 5, 6],
                    index=3,
                    format_func=lambda x: f"{x} months"
                )

                allocate_savings = st.checkbox(
                    "Use my existing savings towards the emergency fund"
                )

                st.write("Choose how to divide your emergency reserve.")

                bank_percentage = st.slider(
                    "Bank savings / Sweep-in FD allocation (%)",
                    min_value=0,
                    max_value=100,
                    value=40
                )

                liquid_percentage = 100 - bank_percentage

                st.write(
                    f"Liquid mutual fund allocation: "
                    f"**{liquid_percentage}%**"
                )

                monthly_contribution = st.number_input(
                    "Monthly emergency fund contribution (₹)",
                    min_value=0.0,
                    value=float(max(0, app.profile.monthly_surplus)),
                    step=500.0
                )

                plan_submitted = st.form_submit_button(
                    "Generate Emergency Fund Plan",
                    type="primary"
                )

                if plan_submitted:

                    try:
                        result = app.create_emergency_fund_plan(
                            target_months=target_months,
                            allocate_existing_savings=allocate_savings,
                            bank_percentage=bank_percentage,
                            liquid_fund_percentage=liquid_percentage,
                            monthly_contribution=monthly_contribution
                        )

                        st.success("Emergency fund plan generated!")

                        st.rerun()

                    except Exception as e:
                        st.error(str(e))

        else:

            plan = app.emergency_plan.calculate()

            st.subheader("Your Emergency Fund Plan")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Target Amount",
                f"₹{plan['target_amount']:,.0f}"
            )

            col2.metric(
                "Existing Savings Allocated",
                f"₹{plan['allocated_existing_savings']:,.0f}"
            )

            col3.metric(
                "Remaining Amount",
                f"₹{plan['remaining_amount']:,.0f}"
            )

            st.write("### Emergency Fund Allocation")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Bank / Sweep-in FD",
                    f"₹{plan['bank_amount']:,.0f}",
                    f"{plan['bank_percentage']}%"
                )

            with col2:
                st.metric(
                    "Liquid Mutual Funds",
                    f"₹{plan['liquid_fund_amount']:,.0f}",
                    f"{plan['liquid_fund_percentage']}%"
                )

            if plan["months_required"] is None:
                st.warning(
                    "Enter a positive monthly contribution "
                    "to estimate completion time."
                )
            else:
                st.metric(
                    "Estimated Completion Time",
                    f"{plan['months_required']} months"
                )

            st.caption(
                "Liquid mutual funds carry market and redemption risks. "
                "They are not equivalent to an instantly accessible "
                "bank savings balance."
            )

            st.divider()

            st.subheader("Confirm Emergency Fund Completion")

            st.write(
                "Enter your actual current emergency fund balance "
                "across your emergency reserve accounts."
            )

            with st.form("emergency_completion_form"):

                accumulated_amount = st.number_input(
                    "Current total emergency fund balance (₹)",
                    min_value=0.0,
                    value=0.0,
                    step=1000.0
                )

                completion_submitted = st.form_submit_button(
                    "Verify Emergency Fund"
                )

                if completion_submitted:

                    try:
                        result = app.confirm_emergency_fund_completed(
                            accumulated_amount=accumulated_amount
                        )

                        if result["status"] == "Completed":
                            st.success(result["message"])
                        else:
                            st.warning(result["message"])

                            st.write(
                                f"Amount still required: "
                                f"₹{result['remaining_amount']:,.0f}"
                            )

                        st.rerun()

                    except Exception as e:
                        st.error(str(e))


# STEP 3: RISK ASSESSMENT
st.header("3. Risk Assessment")

if not app.emergency_fund_completed:

    st.warning(
        "Complete your emergency fund before proceeding "
        "to risk assessment."
    )

elif app.risk_result is not None:

    st.success("Risk assessment completed!")

    risk_result = app.risk_result
    allocation = risk_result["allocation"]

    st.subheader("Your Selected Risk Profile")

    st.write(
        f"**Risk Preference:** {risk_result['risk_preference']}"
    )

    st.write("### Portfolio Allocation")

    allocation_labels = {
        "large_cap": "Large Cap",
        "mid_cap": "Mid Cap",
        "small_cap": "Small Cap",
        "debt_hybrid": "Debt / Hybrid"
    }

    chart_data = pd.DataFrame({
        "Category": [
            allocation_labels[key] for key in allocation
        ],
        "Allocation": list(allocation.values())
    })

    fig = px.pie(
        chart_data,
        names="Category",
        values="Allocation",
        hole=0.4,
        title="Your Investment Allocation"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="label+percent"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.write("### Allocation Details")

    for category, percentage in allocation.items():

        st.write(
            f"**{allocation_labels[category]}:** {percentage}%"
        )

    st.success("You can now proceed to Portfolio Planning.")

else:

    st.write(
        "Choose a risk profile according to your "
        "investment preference."
    )

    risk_preference = st.radio(
        "Select your investment risk profile",
        [
            "Conservative",
            "Moderate",
            "High Risk",
            "Custom Plan"
        ]
    )

    custom_allocation = None

    if risk_preference == "Conservative":

        st.info(
            "A relatively lower-risk allocation with "
            "a larger debt/hybrid component."
        )

    elif risk_preference == "Moderate":

        st.info(
            "A diversified equity-oriented allocation "
            "with large, mid and small-cap exposure."
        )

    elif risk_preference == "High Risk":

        st.warning(
            "High volatility and potentially significant "
            "losses. This allocation has substantial small-cap exposure."
        )

    elif risk_preference == "Custom Plan":

        st.write("### Customize Your Allocation")

        large_cap = st.number_input(
            "Large Cap (%)",
            min_value=0.0,
            max_value=100.0,
            value=40.0,
            step=5.0
        )

        mid_cap = st.number_input(
            "Mid Cap (%)",
            min_value=0.0,
            max_value=100.0,
            value=30.0,
            step=5.0
        )

        small_cap = st.number_input(
            "Small Cap (%)",
            min_value=0.0,
            max_value=100.0,
            value=20.0,
            step=5.0
        )

        debt_hybrid = st.number_input(
            "Debt / Hybrid (%)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            step=5.0
        )

        total = (
            large_cap + mid_cap + small_cap + debt_hybrid
        )

        st.metric("Total Allocation", f"{total:.1f}%")

        custom_allocation = {
            "large_cap": large_cap,
            "mid_cap": mid_cap,
            "small_cap": small_cap,
            "debt_hybrid": debt_hybrid
        }

    if st.button("Generate Risk Assessment", type="primary"):

        try:

            result = app.assess_risk(
                risk_preference=risk_preference,
                custom_allocation=custom_allocation
            )

            st.success("Risk assessment saved successfully!")

            st.rerun()

        except Exception as e:

            st.error(str(e))

st.caption(
    "These are prototype allocation templates, not "
    "personalized financial advice. Mutual fund investments "
    "are subject to market risks."
)

# STEP 4: PORTFOLIO PLANNING
st.divider()
st.header("4. Portfolio Planning")

if not app.emergency_fund_completed:
    st.warning("Complete your emergency fund first.")

elif app.risk_result is None:
    st.warning("Complete Risk Assessment first.")

elif app.portfolio_plan is None:

    st.write(
        "Generate your monthly investment plan "
        "based on your financial profile and risk allocation."
    )

    if st.button("Generate Portfolio Plan", type="primary"):

        try:
            result = app.create_portfolio_plan()

            if result["status"] == "Portfolio Ready":
                st.success("Portfolio plan generated successfully!")
            else:
                st.warning(result["message"])

            st.rerun()

        except Exception as e:
            st.error(str(e))

else:

    plan = app.portfolio_plan

    st.success("Portfolio plan generated successfully!")

    col1, col2 = st.columns(2)

    col1.metric(
        "Monthly Surplus",
        f"₹{plan['monthly_surplus']:,.0f}"
    )

    col2.metric(
        "Monthly Investment Budget",
        f"₹{plan['monthly_investment_budget']:,.0f}"
    )

    st.subheader("Monthly Investment Allocation")

    category_labels = {
        "large_cap": "Large Cap",
        "mid_cap": "Mid Cap",
        "small_cap": "Small Cap",
        "debt_hybrid": "Debt / Hybrid"
    }

    for category, amount in plan[
        "monthly_category_amounts"
    ].items():

        percentage = plan["allocation"][category]

        st.write(
            f"**{category_labels[category]}** "
            f"({percentage}%)"
        )

        st.progress(percentage / 100)

        st.write(f"₹{amount:,.2f} per month")

    st.metric(
        "Total Monthly Investment",
        f"₹{sum(plan['monthly_category_amounts'].values()):,.2f}"
    )

    st.info(
        "This is a proposed allocation plan. "
        "No real investment has been made."
    )

st.divider()

st.caption(
    "FinPilot AI | LangChain + LangGraph | Streamlit | SQLite"
)
# STEP 5: MUTUAL FUND RESEARCH

st.divider()
st.header("5. Mutual Fund Research")

if app.portfolio_plan is None:
    st.warning(
        "Complete Portfolio Planning before accessing Fund Research."
    )
else:
    st.write(
        "Explore mutual funds based on their historical performance "
        "and fund details."
    )

    funds = app.fund_agent.get_all_funds()

    if funds:
        funds_df = pd.DataFrame(funds)

        st.subheader("Available Mutual Funds")

        categories = ["All"] + sorted(
            funds_df["category"].dropna().unique().tolist()
        )

        selected_category = st.selectbox(
            "Filter by Fund Category",
            categories
        )

        if selected_category != "All":
            funds_df = funds_df[
                funds_df["category"] == selected_category
            ]

        st.dataframe(
            funds_df[
                [
                    "scheme_name",
                    "category",
                    "return_1_year",
                    "return_3_year",
                    "return_5_year",
                    "expense_ratio",
                    "aum_crore",
                    "riskometer",
                    "minimum_sip"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        with st.expander("View Data Sources and Last Updated Dates"):
            st.dataframe(
                funds_df[
                    [
                        "scheme_name",
                        "as_of_date",
                        "source"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )
    else:
        st.warning("No mutual fund records found.")


# STEP 6: CATEGORY-BASED SIP INVESTMENT

st.divider()
st.header("6. Start Your Monthly SIPs")

if app.portfolio_plan is None:
    st.warning("Complete Portfolio Planning before starting SIPs.")

elif not app.emergency_fund_completed:
    st.warning("Complete your emergency fund first.")

else:
    plan = app.portfolio_plan

    category_labels = {
        "large_cap": "Large Cap",
        "mid_cap": "Mid Cap",
        "small_cap": "Small Cap",
        "debt_hybrid": "Debt / Hybrid"
    }

    category_amounts = plan["monthly_category_amounts"]

    funds = app.fund_agent.get_all_funds()

    # Match funds to the user's portfolio categories.
    category_funds = {
        "large_cap": [],
        "mid_cap": [],
        "small_cap": [],
        "debt_hybrid": []
    }

    for fund in funds:
        category = fund["category"].strip().lower()

        if category == "large cap" or category.startswith("index"):
            category_funds["large_cap"].append(fund)

        elif category == "mid cap":
            category_funds["mid_cap"].append(fund)

        elif category == "small cap":
            category_funds["small_cap"].append(fund)

        elif "hybrid" in category or "debt" in category:
            category_funds["debt_hybrid"].append(fund)

    st.write(
        "Choose one mutual fund for each category in your portfolio. "
        "FinPilot automatically assigns the planned monthly amount."
    )

    st.subheader("Your Monthly SIP Allocation")

    for category, amount in category_amounts.items():
        if amount > 0:
            st.metric(
                category_labels[category],
                f"₹{amount:,.2f} / month"
            )

    st.divider()

    with st.form("category_sip_form"):

        selected_selections = []

        for category, amount in category_amounts.items():

            if amount <= 0:
                continue

            label = category_labels[category]

            st.subheader(label)
            st.write(f"Monthly SIP amount: **₹{amount:,.2f}**")

            matching_funds = category_funds[category]

            if matching_funds:
                fund_options = [
                    fund["scheme_name"] for fund in matching_funds
                ]

                selected_fund = st.selectbox(
                    f"Select {label} mutual fund",
                    fund_options,
                    key=f"sip_fund_{category}"
                )

                selected_selections.append({
                    "category": category,
                    "scheme_name": selected_fund,
                    "amount": float(amount)
                })

            else:
                st.warning(
                    f"No funds are currently available for {label}. "
                    "Please update the fund dataset before starting SIPs."
                )

        st.divider()

        duration_months = st.selectbox(
            "SIP Duration",
            options=[12, 24, 36, 60, 120],
            index=3,
            format_func=lambda x: f"{x} months ({x // 12} years)"
        )


        confirm_sips = st.checkbox(
            "I confirm that I want to create these simulated SIP records. "
            "No real money will be invested."
        )

        start_sip_submitted = st.form_submit_button(
            "Start All SIPs",
            type="primary"
        )

    if start_sip_submitted:

        
        try:
            if len(selected_selections) != sum(
                1 for amount in category_amounts.values() if amount > 0
            ):
                raise ValueError(
                    "A mutual fund must be available for every category "
                    "with a non-zero allocation."
                )

            if not confirm_sips:
                raise ValueError(
                    "Please confirm before starting simulated SIPs."
                )

            results = app.start_category_sips(
                selections=selected_selections,
                duration_months=duration_months
            )

            st.success("All simulated SIPs have been created successfully!")

            st.subheader("Individual SIP Projections")

            total_invested = 0
            total_estimated_value = 0

            for result in results:
                sip = result["sip"]

                total_invested += sip["total_invested"]
                total_estimated_value += sip["estimated_value"]

                with st.expander(
                    f"{sip['scheme_name']} — "
                    f"₹{sip['monthly_sip']:,.0f}/month",
                    expanded=True
                ):
                    st.write(f"**Category:** {result['category']}")

                    st.write(
                        f"**Assumed annual return:** "
                        f"{result['assumed_annual_return']}%"
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Monthly SIP",
                        f"₹{sip['monthly_sip']:,.2f}"
                    )

                    col2.metric(
                        "Total Invested",
                        f"₹{sip['total_invested']:,.2f}"
                    )

                    col1, col2 = st.columns(2)

                    col1.metric(
                        f"Estimated Value after {duration_months} months",
                        f"₹{sip['estimated_value']:,.2f}"
                    )

                    col2.metric(
                        "Estimated Gain",
                        f"₹{sip['estimated_gain']:,.2f}"
                    )

            total_estimated_value = round(total_estimated_value, 2)
            total_invested = round(total_invested, 2)

            st.divider()
            st.subheader("Your Combined Investment Projection")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Monthly SIP",
                f"₹{sum(item['amount'] for item in selected_selections):,.2f}"
            )

            col2.metric(
                "Total Amount Invested",
                f"₹{total_invested:,.2f}"
            )

            col3.metric(
                "Estimated Portfolio Value",
                f"₹{total_estimated_value:,.2f}"
            )

            st.metric(
                "Estimated Total Gain",
                f"₹{total_estimated_value - total_invested:,.2f}"
            )

            st.info(
                "These projections use assumed annual returns and "
                "a monthly SIP calculation. Actual returns are not "
                "guaranteed. Mutual fund investments can lose value. "
                "No real money was invested."
            )

        except Exception as e:
            st.error(str(e))


    


    # TRANSACTION HISTORY
    st.subheader("Simulated Transaction History")

    transaction_history = app.get_transaction_history()

    if transaction_history:
        transaction_history_df = pd.DataFrame(transaction_history)

        st.dataframe(
            transaction_history_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No simulated transactions yet.")


st.divider()

st.caption(
    "FinPilot AI | LangChain + LangGraph | Streamlit | SQLite"
)
