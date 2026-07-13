from graph.state import SalesState
from services.google_maps_service import search_businesses


def lead_finder_agent(state: SalesState):

    print("LEAD FINDER AGENT EXECUTED")

    query = state["user_query"]

    print("QUERY:", query)

    businesses = search_businesses(query)

    print("BUSINESSES FOUND:", businesses)

    leads = []

    for business in businesses:

        company = business.get(
            "displayName",
            {}
        ).get(
            "text",
            "Unknown"
        )

        address = business.get(
            "formattedAddress",
            ""
        )

        rating = business.get(
            "rating",
            0
        )

        website = business.get(
            "websiteUri",
            "Not Found"
        )

        leads.append(
    {
        "company": business.get("displayName", {}).get("text", "Unknown"),
        "address": business.get("formattedAddress", ""),
        "rating": business.get("rating", 0),
        "website": business.get("websiteUri", "Not Found")
    }
)
        

    print("LEADS:", leads)

    state["leads"] = leads[:3]

    return state