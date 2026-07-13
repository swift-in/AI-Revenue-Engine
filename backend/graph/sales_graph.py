from langgraph.graph import StateGraph, END

from graph.state import SalesState

from agents.lead_finder_agent import lead_finder_agent
from agents.website_finder_agent import website_finder_agent
from agents.contact_finder_agent import contact_finder_agent
from agents.research_agent import research_agent
from agents.scoring_agent import scoring_agent
from agents.sales_strategy_agent import sales_strategy_agent
from agents.outreach_agent import outreach_agent
from agents.report_agent import report_agent
from agents.export_agent import export_agent


workflow = StateGraph(SalesState)


# =====================
# NODES
# =====================

workflow.add_node(
    "lead_finder",
    lead_finder_agent
)

workflow.add_node(
    "website_finder",
    website_finder_agent
)

workflow.add_node(
    "contact_finder",
    contact_finder_agent
)

workflow.add_node(
    "research",
    research_agent
)

workflow.add_node(
    "scoring",
    scoring_agent
)

workflow.add_node(
    "sales_strategy",
    sales_strategy_agent
)

workflow.add_node(
    "outreach",
    outreach_agent
)

workflow.add_node(
    "report",
    report_agent
)

workflow.add_node(
    "export",
    export_agent
)


# =====================
# ENTRY POINT
# =====================

workflow.set_entry_point(
    "lead_finder"
)


# =====================
# FLOW
# =====================

workflow.add_edge(
    "lead_finder",
    "website_finder"
)

workflow.add_edge(
    "website_finder",
    "contact_finder"
)

workflow.add_edge(
    "contact_finder",
    "research"
)

workflow.add_edge(
    "research",
    "scoring"
)

workflow.add_edge(
    "scoring",
    "sales_strategy"
)

workflow.add_edge(
    "sales_strategy",
    "outreach"
)

workflow.add_edge(
    "outreach",
    "report"
)

workflow.add_edge(
    "report",
    "export"
)

workflow.add_edge(
    "export",
    END
)


sales_graph = workflow.compile()