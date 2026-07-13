from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(result):

    pdf_file = "AI_Revenue_Report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "NAVORA AI - AI Revenue Engine",
            styles["Title"]
        )
    )

    content.append(
        Paragraph(
            "Lead Generation Report",
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 20))

    for i, lead in enumerate(result["leads"]):

        contact = (
            result["contacts"][i]
            if i < len(result["contacts"])
            else {}
        )

        score = (
            result["scores"][i]
            if i < len(result["scores"])
            else {}
        )

        strategy = (
            result["strategies"][i]
            if i < len(result["strategies"])
            else {}
        )

        content.append(
            Paragraph(
                f"<b>{lead['company']}</b>",
                styles["Heading2"]
            )
        )

        content.append(
            Paragraph(
                f"Address: {lead['address']}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Rating: {lead['rating']}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Email: {contact.get('email','Not Found')}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Phone: {contact.get('phone','Not Found')}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Score: {score.get('score',0)}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Priority: {score.get('priority','N/A')}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Recommended Service: {strategy.get('recommended_service','N/A')}",
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                f"Expected ROI: {strategy.get('expected_roi','N/A')}",
                styles["BodyText"]
            )
        )

        content.append(Spacer(1, 20))

    doc.build(content)

    return pdf_file