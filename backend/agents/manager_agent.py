from graph.state import SalesState


def manager_agent(state: SalesState):

    query = state["user_query"].lower()

    if "lead" in query:
        state["route"] = "lead_workflow"

    elif "proposal" in query:
        state["route"] = "proposal_workflow"

    elif "competitor" in query:
        state["route"] = "research_workflow"

    else:
        state["route"] = "general_workflow"

    return state