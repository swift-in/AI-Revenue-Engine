from graph.state import SalesState
from services.website_search_service import find_website


def website_finder_agent(state: SalesState):

    websites = []

    for lead in state["leads"]:

        website = find_website(
            lead["company"]
        )

        websites.append(
            {
                "company": lead["company"],
                "website": website
            }
        )

    state["websites"] = websites

    return state