from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState
from app.agents.supervisor import supervisor_agent
from app.agents.financial_agent import financial_agent
from app.agents.research_agent import research_agent
from app.agents.risk_agent import risk_agent
from app.agents.validation_agent import validation_agent
from app.agents.response_agent import response_agent
from app.agents.response_guard import response_guard


def route_next_agent(state: AgentState):

    selected = state.get("selected_agents", [])
    completed = state.get("completed_agents", [])

    for agent in ["financial", "research", "risk"]:

        if agent in selected and agent not in completed:
            return agent

    return "validation"


def route_after_validation(state: AgentState):

    if state.get("validation_passed"):
        return "response"

    return "rejection"


def reject_response(state: AgentState):

    return {
        "answer": (
            "Unable to generate a verified answer. "
            "The available evidence is insufficient "
            "or failed validation."
        ),
        "status": "validation_failed",
        "completed_agents": ["rejection"],
        "execution_trace": [{
            "agent": "rejection",
            "status": "validation_failed",
            "llm_used": False
        }]
    }


def build_workflow():

    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_agent.run)
    graph.add_node("financial", financial_agent.run)
    graph.add_node("research", research_agent.run)
    graph.add_node("risk", risk_agent.run)
    graph.add_node("validation", validation_agent.run)
    graph.add_node("response", response_agent.run)
    graph.add_node("response_guard", response_guard.run)
    graph.add_node("rejection", reject_response)

    graph.add_edge(START, "supervisor")

    routes = {
        "financial": "financial",
        "research": "research",
        "risk": "risk",
        "validation": "validation"
    }

    for node in [
        "supervisor",
        "financial",
        "research",
        "risk"
    ]:

        graph.add_conditional_edges(
            node,
            route_next_agent,
            routes
        )

    graph.add_conditional_edges(
        "validation",
        route_after_validation,
        {
            "response": "response",
            "rejection": "rejection"
        }
    )

    graph.add_edge("response", "response_guard")
    graph.add_edge("response_guard", END)
    graph.add_edge("rejection", END)

    return graph.compile()


agent_workflow = build_workflow()
