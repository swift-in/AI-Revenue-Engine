from graph.state import SalesState


def sales_strategy_agent(state: SalesState):

    strategies = []

    for lead in state["leads"]:

        company = lead["company"].lower()

        service = "AI Lead Follow-up System"
        roi = "2x - 4x"
        pricing = "$500 Setup + $200/month"
        closing = "Medium"

        if (
            "gym" in company
            or "fitness" in company
            or "club" in company
        ):

            service = "AI Membership Conversion System"
            roi = "4x - 6x"
            pricing = "$800 Setup + $300/month"
            closing = "High"

        elif (
            "dental" in company
            or "dentist" in company
            or "clinic" in company
        ):

            service = "AI Appointment Reminder System"
            roi = "3x - 5x"
            pricing = "$700 Setup + $250/month"
            closing = "High"

        elif (
            "restaurant" in company
            or "cafe" in company
            or "food" in company
        ):

            service = "AI WhatsApp Ordering Assistant"
            roi = "3x - 5x"
            pricing = "$600 Setup + $250/month"
            closing = "High"

        elif (
            "real estate" in company
            or "property" in company
            or "realtor" in company
        ):

            service = "AI Lead Qualification Agent"
            roi = "5x - 8x"
            pricing = "$1000 Setup + $400/month"
            closing = "Very High"

        elif (
            "school" in company
            or "college" in company
            or "coaching" in company
            or "academy" in company
        ):

            service = "AI Admission Assistant"
            roi = "4x - 7x"
            pricing = "$900 Setup + $300/month"
            closing = "High"

        strategies.append(
            {
                "company": lead["company"],
                "recommended_service": service,
                "expected_roi": roi,
                "pricing": pricing,
                "closing_probability": closing
            }
        )

    state["strategies"] = strategies

    return state

