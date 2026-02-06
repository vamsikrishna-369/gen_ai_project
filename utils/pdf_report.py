from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch

def generate_pdf(file_path, contract_type, language, audit_data):
    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="TitleStyle",
        fontSize=18,
        spaceAfter=20
    ))
    styles.add(ParagraphStyle(
        name="ClauseStyle",
        fontSize=11,
        spaceAfter=10
    ))
    styles.add(ParagraphStyle(
        name="MetaStyle",
        fontSize=10,
        textColor="grey",
        spaceAfter=14
    ))

    content = []

    # Title
    content.append(Paragraph("GenAI Legal Assistant – Contract Risk Report", styles["TitleStyle"]))
    content.append(Paragraph(f"<b>Contract Type:</b> {contract_type}", styles["MetaStyle"]))
    content.append(Paragraph(f"<b>Detected Language:</b> {language.upper()}", styles["MetaStyle"]))
    content.append(Spacer(1, 0.2 * inch))

    # Clauses
    for i, item in enumerate(audit_data, 1):
        content.append(Paragraph(f"<b>Clause {i}</b>", styles["ClauseStyle"]))
        content.append(Paragraph(item["clause"], styles["ClauseStyle"]))
        content.append(Paragraph(
            f"Risk Level: <b>{item['risk']}</b> | "
            f"Risk Score: <b>{item['score']}</b> | "
            f"Clause Type: <b>{item['type']}</b>",
            styles["MetaStyle"]
        ))
        content.append(Spacer(1, 0.15 * inch))

    doc.build(content)
