from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT_DIR = Path("output/resume")
DOCX_PATH = OUT_DIR / "Piyush_Patel_ATS_Resume.docx"


ACCENT = "0F766E"
TEXT = "111827"
MUTED = "4B5563"


def set_cell_border(paragraph, color="E5E7EB", size="6"):
    p = paragraph._p
    p_pr = p.get_or_add_pPr()
    borders = p_pr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        p_pr.append(borders)
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)


def set_paragraph_spacing(paragraph, before=0, after=0, line=1.0):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line


def add_run(paragraph, text, bold=False, size=9, color=TEXT, italic=False):
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    return run


def add_hyperlink(paragraph, text, url, size=8.5, color=ACCENT):
    part = paragraph.part
    rel_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rel_id)

    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    run_fonts = OxmlElement("w:rFonts")
    run_fonts.set(qn("w:ascii"), "Arial")
    run_fonts.set(qn("w:hAnsi"), "Arial")
    r_pr.append(run_fonts)

    color_el = OxmlElement("w:color")
    color_el.set(qn("w:val"), color)
    r_pr.append(color_el)

    size_el = OxmlElement("w:sz")
    size_el.set(qn("w:val"), str(int(size * 2)))
    r_pr.append(size_el)

    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)

    run.append(r_pr)
    text_el = OxmlElement("w:t")
    text_el.text = text
    run.append(text_el)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def section_heading(doc, title):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=5, after=2, line=1.0)
    add_run(p, title.upper(), bold=True, size=9.5, color=ACCENT)
    set_cell_border(p, color="99F6E4", size="8")
    return p


def bullet(doc, chunks):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.first_line_indent = Inches(-0.08)
    set_paragraph_spacing(p, before=0, after=1, line=0.94)
    for chunk in chunks:
      if isinstance(chunk, str):
          add_run(p, chunk, size=8.5)
      else:
          add_run(
              p,
              chunk.get("text", ""),
              bold=chunk.get("bold", False),
              italic=chunk.get("italic", False),
              size=chunk.get("size", 8.5),
              color=chunk.get("color", TEXT),
          )
    return p


def plain_para(doc, text, size=8.7, after=1, color=TEXT):
    p = doc.add_paragraph()
    set_paragraph_spacing(p, before=0, after=after, line=0.95)
    add_run(p, text, size=size, color=color)
    return p


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.38)
    section.bottom_margin = Inches(0.38)
    section.left_margin = Inches(0.46)
    section.right_margin = Inches(0.46)

    styles = doc.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(8.6)
    styles["Normal"].font.color.rgb = RGBColor.from_string(TEXT)
    styles["List Bullet"].font.name = "Arial"
    styles["List Bullet"].font.size = Pt(8.5)

    # Header
    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(name, before=0, after=0, line=1.0)
    add_run(name, "PIYUSH PATEL", bold=True, size=19, color=TEXT)

    role = doc.add_paragraph()
    role.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(role, before=0, after=1, line=1.0)
    add_run(role, "Web Developer", bold=True, size=10, color=ACCENT)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_paragraph_spacing(contact, before=0, after=2, line=1.0)
    add_run(contact, "+91 9584148355 | ", size=8.4, color=MUTED)
    add_hyperlink(contact, "piyushpatel.121619@gmail.com", "mailto:piyushpatel.121619@gmail.com", size=8.4)
    add_run(contact, " | ", size=8.4, color=MUTED)
    add_hyperlink(contact, "linkedin.com/in/piyush-patel-6b29ab381", "https://linkedin.com/in/piyush-patel-6b29ab381", size=8.4)
    add_run(contact, " | ", size=8.4, color=MUTED)
    add_hyperlink(contact, "github.com/piyushpatel-137", "https://github.com/piyushpatel-137", size=8.4)

    rule = doc.add_paragraph()
    set_paragraph_spacing(rule, before=0, after=3, line=1.0)
    set_cell_border(rule, color=ACCENT, size="12")

    section_heading(doc, "Career Objective")
    plain_para(
        doc,
        "Web Developer skilled in React.js, Next.js, Java, and database-driven application development, focused on building scalable and user-friendly applications.",
        size=8.8,
        after=1,
    )

    section_heading(doc, "Technical Skills")
    plain_para(
        doc,
        "Java, Object-Oriented Programming (OOP), React.js, Next.js, JavaScript, HTML, CSS, Tailwind CSS, REST APIs, TiDB, MySQL, Git, GitHub",
        size=8.6,
        after=1,
    )

    section_heading(doc, "Projects")
    projects = [
        (
            "My Fuel",
            "Full-stack fuel expense management application for tracking vehicles, fuel records, mileage, and cost analytics with React and TiDB.",
            "Live: my-fuel-theta.vercel.app | GitHub: github.com/piyushpatel-137/My_Fuel",
        ),
        (
            "Student Hub",
            "Student collaboration platform with resource sharing, announcements, and academic updates.",
            "GitHub: github.com/piyushpatel-137/Student_Hub",
        ),
        (
            "Hospital Management System",
            "Java-based application for managing patient records, doctor details, appointments, and hospital operations.",
            "GitHub: github.com/piyushpatel-137/Hospital-Management-System",
        ),
        (
            "Ticket Booking System",
            "Console-based Java application for ticket booking, seat management, and booking summaries.",
            "GitHub: github.com/piyushpatel-137/Ticket-Booking-System",
        ),
        (
            "Sustaina_Mind",
            "AI-powered sustainability web app using React and Python backend.",
            "GitHub: github.com/piyushpatel-137/Sustaina_Mind",
        ),
    ]
    for title, description, link in projects:
        bullet(
            doc,
            [
                {"text": f"{title}: ", "bold": True},
                description,
                {"text": f" {link}", "color": MUTED},
            ],
        )

    section_heading(doc, "Education")
    education = [
        (
            "BCA (Bachelor of Computer Applications)",
            "Renaissance University, Indore, Madhya Pradesh",
            "Present | CGPA: 7.25 / 10",
        ),
        (
            "Class XII (Commerce)",
            "Raos Rukmani Devi Public School, Rajmarg, Narsinghpur, Madhya Pradesh",
            "2023",
        ),
        (
            "Class X",
            "Raos Rukmani Devi Public School, Rajmarg, Narsinghpur, Madhya Pradesh",
            "2021",
        ),
    ]
    for degree, school, meta in education:
        bullet(
            doc,
            [
                {"text": f"{degree}: ", "bold": True},
                f"{school} | {meta}",
            ],
        )

    section_heading(doc, "Languages and Interests")
    plain_para(
        doc,
        "Languages: Hindi, English | Interests: Web Development, Coding, Technology",
        size=8.6,
        after=0,
    )

    doc.save(DOCX_PATH)
    print(DOCX_PATH)


if __name__ == "__main__":
    build()
