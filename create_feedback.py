
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, "Feedback_Report.docx")

doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)

style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)

title = doc.add_heading(
    "INDIVIDUAL TECHNICAL PROGRESS AND CONTRIBUTION REPORT",
    level=1
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("PS18 – V2V Off Highway Connectivity")
run.bold = True
run.font.size = Pt(13)

doc.add_heading("1. Difficulty Level", level=2)
doc.add_paragraph("Medium")

doc.add_heading("2. Current Progress", level=2)
projects = [
    "PS12 – Suspension Digital Twin: Implementation, dashboard, documentation, presentation, demonstration video and GitHub upload completed.",
    "PS14 – Software Defined Vehicle Validation: Project implementation, documentation and GitHub submission completed.",
    "PS16 – ADAS Highway Overtaking: Project implementation, documentation and GitHub submission completed.",
    "PS18 – V2V Off Highway Connectivity: Project implementation, dashboard, documentation, demonstration video and GitHub submission completed."
]

for item in projects:
    doc.add_paragraph(item, style="List Bullet")

doc.add_paragraph(
    "Final verification of the remaining internship submission activities is in progress."
)

doc.add_heading("3. Technical Challenges", level=2)
doc.add_paragraph(
    "Understanding Vehicle-to-Vehicle (V2V) communication concepts, "
    "analysing off-highway connectivity scenarios, processing communication "
    "and vehicle data, integrating project modules, developing the dashboard, "
    "testing outputs and resolving dataset-path and execution issues."
)

doc.add_heading("4. Learning Outcomes", level=2)
doc.add_paragraph(
    "Gained practical experience in Python programming, V2V communication, "
    "vehicle connectivity, data analysis, communication performance evaluation, "
    "risk analysis, Streamlit dashboard development, testing, debugging and GitHub."
)

doc.add_heading("5. Individual Contribution", level=2)
doc.add_paragraph(
    "Contributed to project development, source-code implementation and "
    "integration, dataset processing, dashboard development, testing, result "
    "preparation, technical documentation, presentation preparation, "
    "demonstration video recording and GitHub repository management."
)

doc.add_heading("6. Additional Support Required", level=2)
doc.add_paragraph(
    "Further guidance on real-world V2V communication, vehicle connectivity "
    "testing, practical deployment, network performance evaluation and "
    "improving system reliability would be helpful."
)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
footer.add_run("Internship – Individual Technical Progress Report")

doc.save(OUTPUT_FILE)

print("PS18 feedback report created successfully!")
print("Saved at:", OUTPUT_FILE)
