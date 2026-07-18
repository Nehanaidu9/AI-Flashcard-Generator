from fpdf import FPDF
import os
from datetime import datetime


class PDFGenerator:

    def __init__(self):
        self.pdf = FPDF()
        self.pdf.set_auto_page_break(auto=True, margin=15)

    def header(self, title):
        self.pdf.set_font("Helvetica", "B", 18)
        self.pdf.cell(0, 10, title, ln=True, align="C")

        self.pdf.set_font("Helvetica", "", 10)
        self.pdf.cell(
            0,
            8,
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            ln=True,
            align="C",
        )

        self.pdf.ln(8)

    def add_section(self, heading, content):

        self.pdf.set_font("Helvetica", "B", 14)
        self.pdf.set_text_color(0, 0, 180)
        self.pdf.multi_cell(0, 8, heading)

        self.pdf.ln(2)

        self.pdf.set_font("Helvetica", "", 12)
        self.pdf.set_text_color(0, 0, 0)
        self.pdf.multi_cell(0, 7, content)

        self.pdf.ln(5)

    def save(self, filename):
        self.pdf.output(filename)


def generate_pdf(
    topic,
    summary,
    flashcards,
    questions,
    quiz,
    filename=None,
):

    if filename is None:
        filename = f"{topic.replace(' ','_')}.pdf"

    os.makedirs("generated_pdfs", exist_ok=True)

    filepath = os.path.join("generated_pdfs", filename)

    pdf = PDFGenerator()

    pdf.pdf.add_page()

    pdf.header("AI Flashcard Generator")

    pdf.add_section("Topic", topic)

    pdf.add_section("Summary", summary)

    pdf.add_section("Flashcards", flashcards)

    pdf.add_section("Important Questions & Answers", questions)

    pdf.add_section("Quiz", quiz)

    pdf.save(filepath)

    return filepath