from graph.state import SalesState
from services.gemini_service import ask_llm


def outreach_agent(state: SalesState):

    outreach_results = []

    for research in state["research"]:

        company = research["company"]
        analysis = research["analysis"]

        prompt = f"""
You are an AI sales expert.

Business:
{company}

Research:
{analysis}

Write a short personalized cold outreach message.

Rules:
- Under 120 words
- Friendly
- Professional
- Mention one pain point
- Mention one AI opportunity
- End with a CTA

Output only the message.
"""

        try:

            message = ask_llm(prompt)

        except Exception as e:

            print("OUTREACH ERROR:", e)

            message = f"""
Hi {company} Team,

I noticed there may be opportunities to improve lead follow-up and customer engagement.

We help businesses install AI systems that automate lead handling, customer support, and follow-ups.

Would you be open to seeing a quick demo?

Regards,
AI Revenue Engine
"""

        outreach_results.append(
            {
                "company": company,
                "outreach": message
            }
        )

    print("Outreach Count:", len(outreach_results))

    state["outreach"] = outreach_results

    return state