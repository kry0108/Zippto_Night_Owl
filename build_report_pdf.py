from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, ListFlowable, ListItem
)

BASE = Path(__file__).resolve().parent
REPORTS = BASE / "reports"
OUTPUT = REPORTS / "Zippto_Night_Owl_Final_Report.pdf"

files = [
    ("M1 - Data Quality", "m1_data_quality.md"),
    ("M3 - Business Answers", "m3_business_answers.md"),
    ("M3 - Query Evidence", "m3_query_evidence.md"),
    ("M4 - Experiment Readout", "m4_experiment_readout.md"),
    ("M6 - CFO Memo", "m6_cfo_memo.md"),
    ("M7 - AI Judgment", "m7_ai_judgment.md"),
]

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontSize=25, leading=32, alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"), spaceAfter=18
))
styles.add(ParagraphStyle(
    name="CoverSub", parent=styles["Normal"],
    fontSize=12, leading=18, alignment=TA_CENTER
))
styles.add(ParagraphStyle(
    name="SectionTitle", parent=styles["Heading1"],
    fontSize=19, leading=24, textColor=colors.HexColor("#17365D"),
    spaceAfter=16
))
styles.add(ParagraphStyle(
    name="H2Custom", parent=styles["Heading2"],
    fontSize=13, leading=17, textColor=colors.HexColor("#24527A"),
    spaceBefore=10, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"],
    fontSize=9, leading=13, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="SmallCustom", parent=styles["BodyText"],
    fontSize=7.5, leading=10
))

def inline_format(text):
    text = escape(text)
    text = re.sub(r"`([^`]+)`", r'<font name="Courier">\1</font>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)
    return text

def split_table_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]

def parse_markdown(path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    story = []
    paragraph_lines = []
    bullets = []

    def flush_paragraph():
        if paragraph_lines:
            text = " ".join(x.strip() for x in paragraph_lines)
            story.append(Paragraph(inline_format(text), styles["BodyCustom"]))
            paragraph_lines.clear()

    def flush_bullets():
        if bullets:
            items = [
                ListItem(Paragraph(inline_format(x), styles["BodyCustom"]))
                for x in bullets
            ]
            story.append(ListFlowable(
                items, bulletType="bullet", leftIndent=16,
                bulletFontSize=7
            ))
            bullets.clear()

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        if not line:
            flush_paragraph()
            flush_bullets()
            i += 1
            continue

        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|"):
            flush_paragraph()
            flush_bullets()
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1

            rows = [split_table_row(x) for x in table_lines]
            if len(rows) > 1 and all(
                re.fullmatch(r"[\s:|-]+", c or "-")
                for c in rows[1]
            ):
                rows.pop(1)

            data = [
                [Paragraph(inline_format(c), styles["SmallCustom"]) for c in row]
                for row in rows
            ]
            col_count = max(len(row) for row in data)
            data = [row + [""] * (col_count - len(row)) for row in data]

            table = Table(data, repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F1")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#17365D")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B7C9D6")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]))
            story.extend([table, Spacer(1, 8)])
            continue

        if line.startswith("#"):
            flush_paragraph()
            flush_bullets()
            level = len(line) - len(line.lstrip("#"))
            heading = line.lstrip("#").strip()
            style = styles["H2Custom"] if level >= 2 else styles["Heading2"]
            story.append(Paragraph(inline_format(heading), style))
        elif line.startswith(("- ", "* ", "+ ")):
            flush_paragraph()
            bullets.append(line[2:].strip())
        elif re.match(r"^\d+[.)]\s+", line):
            flush_paragraph()
            bullets.append(re.sub(r"^\d+[.)]\s+", "", line))
        elif line in ("---", "***", "___"):
            flush_paragraph()
            flush_bullets()
            story.append(Spacer(1, 5))
        else:
            flush_bullets()
            paragraph_lines.append(line)

        i += 1

    flush_paragraph()
    flush_bullets()
    return story

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(20 * mm, 12 * mm, "Zippto Night Owl | Final Report")
    canvas.drawRightString(190 * mm, 12 * mm, f"Page {doc.page}")
    canvas.restoreState()

for _, filename in files:
    if not (REPORTS / filename).exists():
        raise FileNotFoundError(f"Missing report: {filename}")

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4,
    rightMargin=18 * mm, leftMargin=18 * mm,
    topMargin=18 * mm, bottomMargin=20 * mm,
    title="Zippto Night Owl - Final Report",
    author="Khushboo Yadav"
)

story = [
    Spacer(1, 48 * mm),
    Paragraph("ZIPPTO NIGHT OWL", styles["CoverTitle"]),
    Paragraph("Night-Time Quick Commerce: Data Analysis and Unit Economics",
              styles["CoverSub"]),
    Spacer(1, 12 * mm),
    Paragraph("Final Project Report", styles["CoverSub"]),
    Spacer(1, 8 * mm),
    Paragraph("Prepared by: Khushboo Yadav", styles["CoverSub"]),
    Paragraph("India AI Open - Data Analyst (Gen AI) Build", styles["CoverSub"]),
    Spacer(1, 35 * mm),
    Paragraph("December 2026", styles["CoverSub"]),
    PageBreak(),
    Paragraph("Contents", styles["SectionTitle"]),
]

for title, _ in files:
    story.append(Paragraph("• " + escape(title), styles["BodyCustom"]))

story.append(PageBreak())

for index, (title, filename) in enumerate(files):
    if index > 0:
        story.append(PageBreak())
    story.append(Paragraph(escape(title), styles["SectionTitle"]))
    story.extend(parse_markdown(REPORTS / filename))

doc.build(story, onFirstPage=add_page_number, onLaterPages=add_page_number)

print(f"PDF created successfully: {OUTPUT}")
print(f"File size: {OUTPUT.stat().st_size:,} bytes")
