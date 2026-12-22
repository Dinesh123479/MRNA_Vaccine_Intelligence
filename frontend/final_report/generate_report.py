
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether
)

BASE_DIR = Path(__file__).resolve().parents[2]
REPORT_DIR = BASE_DIR / "reports"
OUTPUT_FILE = Path(__file__).resolve().parent / "MRNA_Vaccine_Updated_Report.pdf"

REPORT_DIR.mkdir(exist_ok=True)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=24,
    leading=31,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#174A7E"),
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading1"],
    fontSize=16,
    leading=21,
    textColor=colors.HexColor("#174A7E"),
    spaceBefore=15,
    spaceAfter=9
))

styles.add(ParagraphStyle(
    name="SubHeading",
    parent=styles["Heading2"],
    fontSize=12,
    textColor=colors.HexColor("#2176AE"),
    spaceBefore=9,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=14,
    spaceAfter=7
))

styles.add(ParagraphStyle(
    name="SmallCustom",
    parent=styles["BodyText"],
    fontSize=8,
    leading=11
))


def add_paragraph(story, text, style="BodyCustom"):
    story.append(Paragraph(text, styles[style]))


def add_table(story, data, widths=None):
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#174A7E")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B8C7D9")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EDF4FA")]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(table)
    story.append(Spacer(1, 10))


def add_image_if_exists(story, path, width=6.0 * inch):
    if path.exists():
        img = Image(str(path))
        ratio = img.imageHeight / img.imageWidth
        img.drawWidth = width
        img.drawHeight = width * ratio
        img.hAlign = "CENTER"
        story.append(img)
        story.append(Spacer(1, 12))
    else:
        add_paragraph(
            story,
            f"Image not found locally: {path.name}. "
            "Add this image to the reports folder to include it."
        )


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(0.65 * inch, 0.4 * inch,
                      "mRNA Vaccine Clinical Intelligence Platform")
    canvas.drawRightString(7.85 * inch, 0.4 * inch,
                           f"Page {doc.page}")
    canvas.restoreState()


story = []

# COVER PAGE
story.append(Spacer(1, 1.2 * inch))
add_paragraph(story, "mRNA Vaccine Clinical<br/>Intelligence Platform",
              "CoverTitle")
add_paragraph(
    story,
    "Updated Technical Project Report",
    "Heading2"
)
story.append(Spacer(1, 20))

add_paragraph(story, "<b>Project:</b> mRNA Vaccine Clinical Intelligence Platform")
add_paragraph(story, "<b>Project Type:</b> Educational AI and Research Prototype")
add_paragraph(story, "<b>Report Date:</b> 23 December 2026")
add_paragraph(story, "<b>Repository:</b> "
              "https://github.com/Dinesh123479/MRNA_Vaccine_Intelligence")
story.append(Spacer(1, 25))

add_paragraph(
    story,
    "This report documents the implemented project architecture, "
    "five AI research modules, API integration, testing results, "
    "visual outputs, and known limitations."
)

story.append(PageBreak())

# ABSTRACT
add_paragraph(story, "1. Project Overview", "SectionHeading")
add_paragraph(
    story,
    "The mRNA Vaccine Clinical Intelligence Platform is an educational "
    "software prototype that combines machine learning, an illustrative "
    "self-attention demonstration, document retrieval, structured report "
    "generation, and a combined research dashboard. It provides a web "
    "interface through which users can explore the implemented modules."
)

add_paragraph(story, "2. Technology Stack", "SectionHeading")
add_table(story, [
    ["Technology", "Purpose"],
    ["Python", "AI and backend development"],
    ["FastAPI", "Backend API services"],
    ["React and Vite", "Frontend user interface"],
    ["Pandas and scikit-learn", "Data processing and machine learning"],
    ["Sentence Transformers", "Text embeddings"],
    ["ChromaDB", "Persistent vector database"],
    ["Pydantic", "Structured data validation"],
    ["Matplotlib and Seaborn", "Research visualizations"],
])

# ARCHITECTURE
add_paragraph(story, "3. System Architecture", "SectionHeading")
add_paragraph(
    story,
    "<b>Frontend:</b> React and Vite provide the user interface.<br/>"
    "<b>Backend:</b> FastAPI exposes endpoints for the research modules.<br/>"
    "<b>AI layer:</b> Supervised ML, attention, RAG, structured reports, "
    "and dashboard generation.<br/>"
    "<b>Storage:</b> Local research files and persistent ChromaDB storage.<br/>"
    "<b>Outputs:</b> JSON, Markdown, heatmap, and combined dashboard."
)
add_paragraph(
    story,
    "The frontend communicates with the backend through API requests. "
    "The backend invokes the corresponding research module and returns "
    "results to the frontend."
)

# MODULE 1
add_paragraph(story, "4. Module 1 - Supervised Machine Learning", "SectionHeading")
add_paragraph(
    story,
    "This module uses a synthetic educational dataset containing 500 "
    "records. The data is divided into 400 training records and 100 "
    "testing records. Preprocessing includes numeric imputation, "
    "categorical encoding, and feature scaling."
)
add_table(story, [
    ["Metric", "Logistic Regression", "Random Forest"],
    ["Accuracy", "0.7300", "0.6300"],
    ["Precision", "0.7391", "0.6111"],
    ["Recall", "0.6939", "0.6735"],
    ["F1 Score", "0.7158", "0.6408"],
    ["ROC-AUC", "0.7731", "0.7053"],
])
add_paragraph(
    story,
    "<b>Selected model:</b> Logistic Regression, based on the observed "
    "test ROC-AUC comparison."
)
add_paragraph(
    story,
    "<b>Confusion matrix:</b> Logistic Regression [[39, 12], [15, 34]]; "
    "Random Forest [[30, 21], [16, 33]]."
)
add_paragraph(
    story,
    "<b>Limitation:</b> Selecting the model using test ROC-AUC introduces "
    "test-set selection bias. A separate validation set or cross-validation "
    "should be used in a future improvement."
)

# MODULE 2
add_paragraph(story, "5. Module 2 - Self-Attention Demonstration", "SectionHeading")
add_paragraph(
    story,
    "This module demonstrates Query (Q), Key (K), and Value (V) "
    "projections using a small illustrative numeric sequence. It computes "
    "scaled dot-product attention and generates an attention heatmap."
)
add_paragraph(
    story,
    "<b>Output:</b> reports/attention_heatmap.png"
)
add_image_if_exists(story, REPORT_DIR / "attention_heatmap.png", 5.5 * inch)
add_paragraph(
    story,
    "This is a mathematical demonstration using illustrative input, "
    "not an analysis of patient data."
)

# MODULE 3
add_paragraph(story, "6. Module 3 - Embeddings and ChromaDB RAG", "SectionHeading")
add_paragraph(
    story,
    "The Retrieval-Augmented Generation research module extracts text "
    "from local TXT and DOCX educational documents, creates text chunks, "
    "generates sentence embeddings, and stores them in a persistent "
    "ChromaDB collection."
)
add_table(story, [
    ["Test Detail", "Observed Result"],
    ["Documents processed", "2"],
    ["Chunks created", "4"],
    ["Retrieval tests", "5"],
    ["Storage test latency", "71.60 ms"],
    ["Warnings test latency", "136.32 ms"],
    ["Adverse event test latency", "127.38 ms"],
    ["Age bands test latency", "29.20 ms"],
    ["Limitations test latency", "118.04 ms"],
    ["Mean latency", "96.51 ms"],
])
add_paragraph(
    story,
    "The current implementation uses approximately 400-word chunks "
    "with 50-word overlap. This is word-based chunking, not token-based "
    "chunking."
)
add_paragraph(
    story,
    "Retrieved adverse-event reports are informational records and do "
    "not establish that a vaccine caused an event."
)

# MODULE 4
add_paragraph(story, "7. Module 4 - Pydantic Structured Reports", "SectionHeading")
add_paragraph(
    story,
    "Pydantic models validate structured research report fields. "
    "The module generates a JSON report and a Markdown report after "
    "validation."
)
add_paragraph(
    story,
    "<b>Generated files:</b><br/>"
    "reports/structured_research_report.json<br/>"
    "reports/structured_research_report.md"
)
add_paragraph(
    story,
    "The current report contains configured project metrics and "
    "summaries. Its values are not automatically refreshed from every "
    "new experiment."
)

# MODULE 5
add_paragraph(story, "8. Module 5 - Combined Research Dashboard", "SectionHeading")
add_paragraph(
    story,
    "The combined dashboard presents three visualizations: a ROC curve, "
    "the attention heatmap, and a retrieval latency chart."
)
add_paragraph(
    story,
    "<b>Output:</b> reports/combined_dashboard.png"
)
add_image_if_exists(story, REPORT_DIR / "combined_dashboard.png", 6.0 * inch)
add_paragraph(
    story,
    "The dashboard currently uses fallback latency values when a "
    "retrieval latency JSON file is unavailable. Automatic latency "
    "logging is a future improvement."
)

# API
add_paragraph(story, "9. FastAPI Integration", "SectionHeading")
add_paragraph(
    story,
    "The following eight endpoints were added and tested through "
    "the API documentation interface."
)
add_table(story, [
    ["Method", "Endpoint"],
    ["GET", "/api/supervised-ml"],
    ["GET", "/api/attention"],
    ["POST", "/api/chroma-index"],
    ["GET", "/api/chroma-search"],
    ["GET", "/api/chroma-tests"],
    ["POST", "/api/structured-report"],
    ["POST", "/api/combined-dashboard"],
    ["GET", "/api/combined-dashboard/image"],
])
add_paragraph(
    story,
    "The backend was tested on port 8001 and the Vite frontend on "
    "port 5173. The existing application was integrated with an "
    "Advanced Research Modules section."
)

# TESTING
add_paragraph(story, "10. Testing and Verification", "SectionHeading")
add_table(story, [
    ["Component", "Verification"],
    ["Supervised ML", "Training and evaluation completed"],
    ["Attention", "Q/K/V computation and heatmap generated"],
    ["ChromaDB RAG", "Index built and five retrieval tests passed"],
    ["Pydantic", "JSON and Markdown report validation passed"],
    ["Combined dashboard", "Three-panel visualization generated"],
    ["FastAPI", "Eight new endpoints tested successfully"],
    ["Frontend", "Advanced Research Modules tested in browser"],
])

# GITHUB
add_paragraph(story, "11. GitHub Repository", "SectionHeading")
add_paragraph(
    story,
    "<b>Repository:</b> "
    "https://github.com/Dinesh123479/MRNA_Vaccine_Intelligence"
)
add_paragraph(story, "<b>Branch:</b> main")
add_paragraph(story, "<b>Latest commit:</b> c214db3")
add_paragraph(
    story,
    "<b>Commit message:</b> Complete mRNA vaccine research intelligence modules"
)
add_paragraph(
    story,
    "Generated model files, the local vector database, synthetic patient "
    "CSV, and course document are excluded from the repository through "
    "the project's ignore configuration."
)

# LIMITATIONS
add_paragraph(story, "12. Limitations and Future Improvements", "SectionHeading")
for item in [
    "Use a separate validation set or cross-validation for model selection.",
    "Improve RAG chunking with token-based chunk sizes and overlap.",
    "Increase the number and diversity of authorized educational documents.",
    "Automatically save measured retrieval latency results.",
    "Generate structured reports dynamically from the latest experiment results.",
    "Add more automated tests and deployment checks.",
]:
    add_paragraph(story, "• " + item)

# DISCLAIMER
add_paragraph(story, "13. Safety and Educational Disclaimer", "SectionHeading")
add_paragraph(
    story,
    "<b>Important:</b> This project is an educational software prototype. "
    "It is not a medical device, clinical decision-support system, or "
    "regulatory tool. It must not be used for diagnosis, treatment, "
    "personalized vaccine dosage, vaccination schedules, or real-world "
    "clinical decisions."
)
add_paragraph(
    story,
    "The dataset is synthetic and educational. Reaction_Score is a "
    "supplied dataset label, not a clinically validated risk score. "
    "The attention module uses illustrative numeric inputs. Educational "
    "reference documents are not medical or regulatory guidance. "
    "Document retrieval does not prove clinical causation or validate "
    "medical claims."
)

add_paragraph(story, "14. Conclusion", "SectionHeading")
add_paragraph(
    story,
    "The updated project integrates five educational AI research modules "
    "with a FastAPI backend and React frontend. The implementation "
    "demonstrates supervised machine learning, attention calculations, "
    "embedding-based retrieval, structured validation, and combined "
    "visual reporting. The project also documents its limitations and "
    "maintains clear boundaries against clinical use."
)

doc = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.65 * inch,
    bottomMargin=0.7 * inch,
)

doc.build(story, onFirstPage=footer, onLaterPages=footer)

print("\nPDF created successfully!")
print(f"Saved at: {OUTPUT_FILE}")
