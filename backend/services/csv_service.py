import csv
import os


def export_csv(result):

    os.makedirs("exports", exist_ok=True)

    filepath = "exports/leads.csv"

    with open(
        filepath,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Company",
            "Address",
            "Rating",
            "Website",
            "Email",
            "Phone",
            "Score",
            "Priority"
        ])

        leads = result.get("leads", [])
        contacts = result.get("contacts", [])
        scores = result.get("scores", [])

        for i, lead in enumerate(leads):

            contact = (
                contacts[i]
                if i < len(contacts)
                else {}
            )

            score = (
                scores[i]
                if i < len(scores)
                else {}
            )

            writer.writerow([
                lead.get("company"),
                lead.get("address"),
                lead.get("rating"),
                lead.get("website"),
                contact.get("email"),
                contact.get("phone"),
                score.get("score"),
                score.get("priority")
            ])

    return filepath