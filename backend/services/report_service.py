import os
from typing import Optional

import config
from backend.services.document_service import list_reports

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas
except ImportError:  # pragma: no cover
    A4 = None
    canvas = None


def generate_report_file(report_id: str) -> Optional[str]:
    reports = list_reports()
    target = next((r for r in reports if r["id"] == report_id), None)
    if target is None:
        return None

    os.makedirs(config.GENERATED_REPORTS_DIR, exist_ok=True)
    if canvas is not None and A4 is not None:
        pdf_path = os.path.join(config.GENERATED_REPORTS_DIR, f"{report_id}.pdf")
        c = canvas.Canvas(pdf_path, pagesize=A4)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(48, 790, f"VERIDEX Forensic Report — {target['id']}")
        c.setFont("Helvetica", 11)
        c.drawString(48, 765, f"Document: {target['documentName']} ({target['documentType']})")
        c.drawString(48, 745, f"Subject: {target['subjectName']} | Risk: {target['riskLevel']} ({target['riskScore']}/100)")
        c.drawString(48, 725, f"Date: {target['dateIso']} {target['timeOfDay']}")
        c.drawString(48, 700, f"Summary: {target['summary']}")
        c.save()
        return pdf_path

    html_path = os.path.join(config.GENERATED_REPORTS_DIR, f"{report_id}.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(
            f"<h1>VERIDEX Report {target['id']}</h1>"
            f"<p>{target['documentName']} — {target['riskLevel']} ({target['riskScore']}/100)</p>"
            f"<p>{target['summary']}</p>"
        )
    return html_path
