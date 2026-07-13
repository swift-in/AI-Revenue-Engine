from graph.state import SalesState
from services.gemini_service import ask_llm


def research_agent(state: SalesState):

    research_results = []

    websites = state.get("websites", [])

    for i, lead in enumerate(state["leads"]):

        website = "Not Found"

        if i < len(websites):
            website = websites[i].get(
                "website",
                "Not Found"
            )

        # Fast fallback if no website
        if website == "Not Found":

            analysis = f"""
Business Type:
Local Business

AI Opportunities:
- WhatsApp Automation
- Lead Follow-up Automation
- Customer Support Chatbot

Sales Opportunities:
- Google Reviews
- Referral Marketing
- Local SEO

Lead Quality Score:
40/100
"""

        else:

            prompt = f"""
Analyze this business.

Company:
{lead['company']}

Website:
{website}

Address:
{lead['address']}

Create a short business analysis.

Format:

Business Type:
...

AI Opportunities:
- ...
- ...
- ...

Sales Opportunities:
- ...
- ...

Lead Quality Score:
XX/100
"""

            try:
                analysis = ask_llm(prompt)

            except Exception as e:

                print("RESEARCH ERROR:", e)

                analysis = """
Business Type:
Local Business

AI Opportunities:
- WhatsApp Automation
- Lead Follow-up

Sales Opportunities:
- Referral Marketing

Lead Quality Score:
50/100
"""

        research_results.append(
            {
                "company": lead["company"],
                "analysis": analysis
            }
        )

    print("Research Count:", len(research_results))

    state["research"] = research_results

    return state