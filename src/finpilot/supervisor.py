
from typing import TypedDict

from langgraph.graph import StateGraph, START, END


# Shared information passed between agents
class FinPilotState(TypedDict, total=False):
    profile_complete: bool
    emergency_fund_complete: bool
    risk_assessment_complete: bool
    portfolio_plan_complete: bool
    funds_researched: bool
    investment_confirmed: bool
    sip_monitoring_started: bool

    next_agent: str
    active_agent: str
    workflow_status: str


# Supervisor decides which agent should work next
def supervisor_node(state: FinPilotState):

    if not state.get("profile_complete", False):
        next_agent = "financial_profiling"

    elif not state.get("emergency_fund_complete", False):
        next_agent = "emergency_fund"

    elif not state.get("risk_assessment_complete", False):
        next_agent = "risk_assessment"

    elif not state.get("portfolio_plan_complete", False):
        next_agent = "portfolio_planning"

    elif not state.get("funds_researched", False):
        next_agent = "fund_research"

    elif not state.get("investment_confirmed", False):
        next_agent = "investment_execution"

    elif not state.get("sip_monitoring_started", False):
        next_agent = "sip_monitoring"

    else:
        next_agent = "complete"

    return {"next_agent": next_agent}


# Agent routing nodes
def financial_profiling_node(state):
    return {"active_agent": "Financial Profiling Agent"}


def emergency_fund_node(state):
    return {"active_agent": "Emergency Fund Agent"}


def risk_assessment_node(state):
    return {"active_agent": "Risk Assessment Agent"}


def portfolio_planning_node(state):
    return {"active_agent": "Portfolio Planning Agent"}


def fund_research_node(state):
    return {"active_agent": "Fund Research Agent"}


def investment_execution_node(state):
    return {"active_agent": "Investment Execution Agent"}


def sip_monitoring_node(state):
    return {"active_agent": "SIP Monitoring Agent"}


def complete_node(state):
    return {
        "active_agent": "All agents completed",
        "workflow_status": "Complete"
    }


# Build LangGraph workflow
workflow = StateGraph(FinPilotState)

workflow.add_node("supervisor", supervisor_node)

workflow.add_node("financial_profiling", financial_profiling_node)
workflow.add_node("emergency_fund", emergency_fund_node)
workflow.add_node("risk_assessment", risk_assessment_node)
workflow.add_node("portfolio_planning", portfolio_planning_node)
workflow.add_node("fund_research", fund_research_node)
workflow.add_node("investment_execution", investment_execution_node)
workflow.add_node("sip_monitoring", sip_monitoring_node)
workflow.add_node("complete", complete_node)


# Start with the Supervisor
workflow.add_edge(START, "supervisor")


# Supervisor selects the next agent
workflow.add_conditional_edges(
    "supervisor",
    lambda state: state["next_agent"],
    {
        "financial_profiling": "financial_profiling",
        "emergency_fund": "emergency_fund",
        "risk_assessment": "risk_assessment",
        "portfolio_planning": "portfolio_planning",
        "fund_research": "fund_research",
        "investment_execution": "investment_execution",
        "sip_monitoring": "sip_monitoring",
        "complete": "complete"
    }
)


# Each selected agent returns control to the application
for agent in [
    "financial_profiling",
    "emergency_fund",
    "risk_assessment",
    "portfolio_planning",
    "fund_research",
    "investment_execution",
    "sip_monitoring",
    "complete"
]:
    workflow.add_edge(agent, END)


# Compile the graph
finpilot_graph = workflow.compile()


def get_next_agent(state: FinPilotState):
    return finpilot_graph.invoke(state)
