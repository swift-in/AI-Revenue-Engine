from graph.state import SalesState

import requests
import re

from bs4 import BeautifulSoup


def extract_contact(website):

    try:

        headers = {
            "User-Agent":
            "Mozilla/5.0"
        }

        response = requests.get(
            website,
            timeout=10,
            headers=headers
        )

        html = response.text

        emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            html
        )

        phones = re.findall(
            r"\+?\d[\d\s\-\(\)]{8,}\d",
            html
        )

        email = (
            emails[0]
            if emails
            else "Not Found"
        )

        phone = (
            phones[0]
            if phones
            else "Not Found"
        )

        return email, phone

    except Exception:

        return "Not Found", "Not Found"


def contact_finder_agent(state: SalesState):

    contacts = []

    for lead in state["leads"]:

        company = lead["company"]

        website = lead.get(
            "website",
            "Not Found"
        )

        if (
            website != "Not Found"
            and website.startswith("http")
        ):

            email, phone = extract_contact(
                website
            )

        else:

            email = "Not Found"
            phone = "Not Found"

        contacts.append(
            {
                "company": company,
                "email": email,
                "phone": phone
            }
        )

    state["contacts"] = contacts

    return state