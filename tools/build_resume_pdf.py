import re
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas


OUT_DIR = Path("output/resume")
PDF_PATH = OUT_DIR / "Piyush_Patel_ATS_Resume.pdf"

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN_X = 34
TOP = PAGE_HEIGHT - 34
BOTTOM = 32
CONTENT_WIDTH = PAGE_WIDTH - (MARGIN_X * 2)

TEAL = colors.HexColor("#0F766E")
TEXT = colors.HexColor("#111827")
MUTED = colors.HexColor("#4B5563")
LIGHT = colors.HexColor("#D1FAE5")
RULE = colors.HexColor("#CBD5E1")


def text_width(text, font, size):
    return stringWidth(text, font, size)


def wrap_text(text, font, size, max_width):
    words = text.split()
    lines = []
    current = ""

    for word in words:
        trial = word if not current else f"{current} {word}"
        if text_width(trial, font, size) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    return lines


def draw_centered(c, text, y, font="Helvetica", size=10, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(PAGE_WIDTH / 2, y, text)


def draw_rule(c, y, color=RULE, width=0.7):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(MARGIN_X, y, PAGE_WIDTH - MARGIN_X, y)


def section(c, title, y):
    y -= 10
    c.setFont("Helvetica-Bold", 9.4)
    c.setFillColor(TEAL)
    c.drawString(MARGIN_X, y, title.upper())
    y -= 4
    c.setStrokeColor(LIGHT)
    c.setLineWidth(1.1)
    c.line(MARGIN_X, y, PAGE_WIDTH - MARGIN_X, y)
    return y - 8


def paragraph(c, text, x, y, max_width, font="Helvetica", size=8.7, leading=10.8, color=TEXT):
    c.setFont(font, size)
    c.setFillColor(color)
    for line in wrap_text(text, font, size, max_width):
        c.drawString(x, y, line)
        y -= leading
    return y


def link_paragraph(c, text, url, x, y, max_width, font="Helvetica", size=8.45, leading=10.2, color=TEAL):
    c.setFont(font, size)
    c.setFillColor(color)
    for line in wrap_text(text, font, size, max_width):
        c.drawString(x, y, line)
        c.linkURL(url, (x, y - 1, x + text_width(line, font, size), y + size), relative=0, thickness=0)
        y -= leading
    return y


def label_line(c, label, text, y, x=MARGIN_X, max_width=CONTENT_WIDTH):
    label_text = f"{label}: "
    c.setFont("Helvetica-Bold", 8.95)
    c.setFillColor(TEXT)
    c.drawString(x, y, label_text)
    label_width = text_width(label_text, "Helvetica-Bold", 8.95)
    return paragraph(
        c,
        text,
        x + label_width,
        y,
        max_width - label_width,
        size=8.95,
        leading=11.2,
    )


def draw_inline_chunks(c, chunks, x, y, max_width, base_size=8.45, leading=10.2):
    cursor_x = x
    line_y = y

    for chunk in chunks:
        text = chunk["text"]
        font = chunk.get("font", "Helvetica")
        size = chunk.get("size", base_size)
        color = chunk.get("color", TEXT)
        url = chunk.get("url")

        for word_index, word in enumerate(text.split(" ")):
            token = word if word_index == 0 else f" {word}"
            token_width = text_width(token, font, size)

            if cursor_x + token_width > x + max_width and cursor_x > x:
                cursor_x = x
                line_y -= leading
                token = token.lstrip()
                token_width = text_width(token, font, size)

            c.setFont(font, size)
            c.setFillColor(color)
            c.drawString(cursor_x, line_y, token)

            if url:
                c.linkURL(
                    url,
                    (cursor_x, line_y - 1, cursor_x + token_width, line_y + size),
                    relative=0,
                    thickness=0,
                )

            cursor_x += token_width

    return line_y - leading


def bullet(c, chunks, y):
    c.setFillColor(TEAL)
    c.circle(MARGIN_X + 2.5, y + 3, 1.7, fill=1, stroke=0)
    return draw_inline_chunks(c, chunks, MARGIN_X + 11, y, CONTENT_WIDTH - 11)


def simple_bullet(c, text, y, size=8.85, leading=10.9):
    c.setFillColor(TEAL)
    c.circle(MARGIN_X + 3, y + 3.8, 1.7, fill=1, stroke=0)
    return paragraph(c, text, MARGIN_X + 12, y, CONTENT_WIDTH - 12, size=size, leading=leading)


def project_item(c, title, description, link_text, link_url, y):
    x = MARGIN_X + 12
    c.setFillColor(TEAL)
    c.circle(MARGIN_X + 3, y + 4, 1.8, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 9.45)
    c.setFillColor(TEXT)
    c.drawString(x, y, title)
    y -= 11.6

    y = paragraph(c, description, x, y, CONTENT_WIDTH - 12, size=8.85, leading=10.7)
    y = link_paragraph(c, link_text, link_url, x, y + 0.3, CONTENT_WIDTH - 12, size=8.25, leading=9.7, color=MUTED)
    return y - 1.4


def education_item(c, degree, school, meta, y):
    x = MARGIN_X + 12
    c.setFillColor(TEAL)
    c.circle(MARGIN_X + 3, y + 4, 1.8, fill=1, stroke=0)

    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(TEXT)
    c.drawString(x, y, degree)
    c.setFont("Helvetica", 8.7)
    c.setFillColor(MUTED)
    meta_text = f" | {meta}"
    c.drawString(x + text_width(degree, "Helvetica-Bold", 9), y, meta_text)
    y -= 10.8
    y = paragraph(c, school, x, y, CONTENT_WIDTH - 12, size=8.65, leading=10.2)
    return y - 1.2


def build_pdf():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(PDF_PATH), pagesize=A4)
    c.setTitle("Piyush Patel - ATS Resume")
    c.setAuthor("Piyush Patel")

    y = TOP

    draw_centered(c, "PIYUSH PATEL", y, font="Helvetica-Bold", size=24.5, color=TEXT)
    y -= 19.5
    draw_centered(c, "Web Developer", y, font="Helvetica-Bold", size=11.8, color=TEAL)
    y -= 18

    contact_chunks = [
        {"text": "+91 9584148355 | ", "font": "Helvetica", "size": 8.2, "color": MUTED},
        {
            "text": "piyushpatel.121619@gmail.com",
            "font": "Helvetica",
            "size": 8.2,
            "color": TEAL,
            "url": "mailto:piyushpatel.121619@gmail.com",
        },
        {"text": " | ", "font": "Helvetica", "size": 8.2, "color": MUTED},
        {
            "text": "linkedin.com/in/piyush-patel-6b29ab381",
            "font": "Helvetica",
            "size": 8.2,
            "color": TEAL,
            "url": "https://linkedin.com/in/piyush-patel-6b29ab381",
        },
        {"text": " | ", "font": "Helvetica", "size": 8.2, "color": MUTED},
        {
            "text": "github.com/piyushpatel-137",
            "font": "Helvetica",
            "size": 8.2,
            "color": TEAL,
            "url": "https://github.com/piyushpatel-137",
        },
    ]
    contact_line_width = sum(text_width(chunk["text"], chunk["font"], chunk["size"]) for chunk in contact_chunks)
    draw_inline_chunks(c, contact_chunks, (PAGE_WIDTH - contact_line_width) / 2, y, contact_line_width + 2, leading=9)
    y -= 11
    draw_rule(c, y, color=TEAL, width=1.2)
    y -= 5

    y = section(c, "Career Objective", y)
    y = paragraph(
        c,
        "Web Developer skilled in React.js, Next.js, Java, and database-driven application development, focused on building scalable and user-friendly applications.",
        MARGIN_X,
        y,
        CONTENT_WIDTH,
        size=9.05,
        leading=11.4,
    )

    y = section(c, "Technical Skills", y)
    y = label_line(c, "Programming", "Java, Object-Oriented Programming (OOP)", y)
    y = label_line(c, "Frontend", "React.js, Next.js, JavaScript, HTML, CSS, Tailwind CSS, REST APIs", y)
    y = label_line(c, "Database and Tools", "TiDB, MySQL, Git, GitHub", y)
    y -= 1.5

    y = section(c, "Core Strengths", y)
    strengths = [
        "Build responsive web applications with React.js, Next.js, JavaScript, HTML, CSS, and Tailwind CSS.",
        "Develop Java OOP applications for hospital management and ticket booking workflows.",
        "Create database-driven features using TiDB, MySQL, and REST API integration.",
        "Use Git and GitHub for version control, source management, and project collaboration.",
    ]
    for strength in strengths:
        y = simple_bullet(c, strength, y)
        y -= 0.6

    y = section(c, "Projects", y)
    projects = [
        (
            "My Fuel",
            "Full-stack fuel expense management application for tracking vehicles, fuel records, mileage, and cost analytics with React and TiDB.",
            "Live: my-fuel-theta.vercel.app | GitHub: github.com/piyushpatel-137/My_Fuel",
            "https://my-fuel-theta.vercel.app",
        ),
        (
            "Student Hub",
            "Student collaboration platform with resource sharing, announcements, and academic updates.",
            "GitHub: github.com/piyushpatel-137/Student_Hub",
            "https://github.com/piyushpatel-137/Student_Hub",
        ),
        (
            "Hospital Management System",
            "Java-based application for managing patient records, doctor details, appointments, and hospital operations.",
            "GitHub: github.com/piyushpatel-137/Hospital-Management-System",
            "https://github.com/piyushpatel-137/Hospital-Management-System",
        ),
        (
            "Ticket Booking System",
            "Console-based Java application for ticket booking, seat management, and booking summaries.",
            "GitHub: github.com/piyushpatel-137/Ticket-Booking-System",
            "https://github.com/piyushpatel-137/Ticket-Booking-System",
        ),
        (
            "Sustaina_Mind",
            "AI-powered sustainability web app using React and Python backend.",
            "GitHub: github.com/piyushpatel-137/Sustaina_Mind",
            "https://github.com/piyushpatel-137/Sustaina_Mind",
        ),
    ]
    for title, description, link_text, link_url in projects:
        y = project_item(c, title, description, link_text, link_url, y)

    y = section(c, "Education", y)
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
        y = education_item(c, degree, school, meta, y)

    y = section(c, "Languages and Interests", y)
    y = paragraph(
        c,
        "Languages: Hindi, English | Interests: Web Development, Coding, Technology",
        MARGIN_X,
        y,
        CONTENT_WIDTH,
        size=8.95,
        leading=11.1,
    )

    if y < BOTTOM:
        raise RuntimeError(f"Resume overflowed one page by {BOTTOM - y:.1f} pt")

    c.showPage()
    c.save()

    reader = PdfReader(str(PDF_PATH))
    if len(reader.pages) != 1:
        raise RuntimeError(f"Expected one page, got {len(reader.pages)}")

    text = re.sub(r"\s+", " ", reader.pages[0].extract_text())
    required_terms = ["PIYUSH PATEL", "My Fuel", "TiDB", "Hospital Management System", "Sustaina_Mind"]
    missing = [term for term in required_terms if term not in text]
    if missing:
        raise RuntimeError(f"Missing expected text: {missing}")

    print(PDF_PATH)
    print(f"bottom_remaining_points={y - BOTTOM:.1f}")


if __name__ == "__main__":
    build_pdf()
