from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from graph.sales_graph import sales_graph
from fastapi.responses import FileResponse
from services.csv_service import export_csv
from services.pdf_service import export_pdf


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AI Revenue Engine Running"
    }


@app.get("/test-agent")
def test_agent():

    result = sales_graph.invoke(
        {
            "user_query": "Find Gyms in Indore"
        }
    )

    return result


@app.post("/generate-leads")
def generate_leads(query: str):

    result = sales_graph.invoke(
        {
            "user_query": query
        }
    )

    scores = result.get("scores", [])
    leads = result.get("leads", [])
    contacts = result.get("contacts", [])

    hot = len(
        [s for s in scores if s["priority"] == "HOT"]
    )

    warm = len(
        [s for s in scores if s["priority"] == "WARM"]
    )

    cold = len(
        [s for s in scores if s["priority"] == "COLD"]
    )

    avg_score = 0

    if len(scores) > 0:
        avg_score = round(
            sum(s["score"] for s in scores)
            / len(scores),
            1
        )

    websites_found = len(
        [
            lead for lead in leads
            if lead.get("website", "Not Found")
            != "Not Found"
        ]
    )

    contacts_found = len(
        [
            contact for contact in contacts
            if contact.get("email", "Not Found")
            != "Not Found"
        ]
    )

    return {
        "leads": leads,
        "research": result.get("research", []),
        "scores": scores,
        "contacts": contacts,
        "strategies": result["strategies"],
        "outreach": result.get("outreach", []),
        "report": result.get("report", ""),
        "analytics": {
            "hot": hot,
            "warm": warm,
            "cold": cold,
            "avg_score": avg_score,
            "websites_found": websites_found,
            "contacts_found": contacts_found,
            "total_leads": len(leads)
        }
    }
@app.post("/download-csv")
def download_csv(query: str):

    result = sales_graph.invoke(
        {
            "user_query": query
        }
    )

    filepath = export_csv(result)

    return FileResponse(
        filepath,
        filename="leads.csv",
        media_type="text/csv"
    )

@app.post("/download-pdf")
def download_pdf(query: str):

    result = sales_graph.invoke(
        {
            "user_query": query
        }
    )

    filepath = export_pdf(result)

    return FileResponse(
        filepath,
        filename="AI_Revenue_Report.pdf",
        media_type="application/pdf"
    )