from graph.state import SalesState


def report_agent(state: SalesState):

    report = f"""
==============================
AI REVENUE ENGINE REPORT
==============================

User Query:
{state["user_query"]}

Total Leads Found: {len(state["leads"])}

====================================
LEAD ANALYSIS
====================================
"""

    for i, lead in enumerate(state["leads"]):

        research = (
            state["research"][i]
            if i < len(state.get("research", []))
            else {"analysis": "No Research"}
        )

        outreach = (
            state["outreach"][i]
            if i < len(state.get("outreach", []))
            else {"outreach": "No Outreach"}
        )

        score = (
            state["scores"][i]
            if i < len(state.get("scores", []))
            else {"score": 0, "priority": "UNKNOWN"}
        )

        contact = (
            state["contacts"][i]
            if i < len(state.get("contacts", []))
            else {
                "email": "Not Found",
                "phone": "Not Found"
            }
        )

        report += f"""

Company:
{lead.get("company", "N/A")}

Address:
{lead.get("address", "N/A")}

Rating:
{lead.get("rating", "N/A")}

Score:
{score["score"]}

Priority:
{score["priority"]}

Email:
{contact.get("email", "Not Found")}

Phone:
{contact.get("phone", "Not Found")}

Research:
{research["analysis"]}

----------------------------------------
"""

    report += """

====================================
OUTREACH MESSAGES
====================================
"""

    for outreach in state.get("outreach", []):

        report += f"""

Company:
{outreach.get("company", "N/A")}

Message:
{outreach.get("outreach", "No Message")}

----------------------------------------
"""

    state["report"] = report

    return state