from graph.state import SalesState


def scoring_agent(state: SalesState):

    scores = []

    for lead in state["leads"]:

        score = 50

        rating = lead.get("rating", 0)

        if rating >= 4.8:
            score += 30
        elif rating >= 4.5:
            score += 20
        else:
            score += 10

        website = lead.get("website", "Not Found")

        if website != "Not Found":
            score += 20

        if score >= 90:
            priority = "HOT"
        elif score >= 70:
            priority = "WARM"
        else:
            priority = "COLD"

        scores.append(
            {
                "company": lead["company"],
                "score": score,
                "priority": priority
            }
        )

    state["scores"] = scores

    return state