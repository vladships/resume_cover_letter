"""
Document Generator
Generates .docx and .pdf files for resumes and cover letters
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from typing import Dict, Any
import os


class DocumentGenerator:
    """Generate professional documents in .docx and .pdf formats"""

    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate_resume_docx(self, resume: Dict[str, Any], filename: str) -> str:
        """Generate a .docx resume"""
        doc = Document()

        # Set margins
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(0.5)
            section.bottom_margin = Inches(0.5)
            section.left_margin = Inches(0.75)
            section.right_margin = Inches(0.75)

        # Header - Name
        name = doc.add_heading(resume['personal_info']['name'], level=1)
        name.alignment = WD_ALIGN_PARAGRAPH.CENTER
        name_run = name.runs[0]
        name_run.font.size = Pt(24)
        name_run.font.color.rgb = RGBColor(0, 51, 102)

        # Headline
        headline = doc.add_paragraph(resume['personal_info']['headline'])
        headline.alignment = WD_ALIGN_PARAGRAPH.CENTER
        headline_run = headline.runs[0]
        headline_run.font.size = Pt(12)
        headline_run.font.italic = True

        # Contact Info
        contact = resume['personal_info']['contact']
        contact_parts = []
        if contact.get('email'):
            contact_parts.append(contact['email'])
        if contact.get('phone'):
            contact_parts.append(contact['phone'])
        if resume['personal_info'].get('linkedin'):
            contact_parts.append(f"LinkedIn: {resume['personal_info']['linkedin']}")

        if contact_parts:
            contact_para = doc.add_paragraph(' | '.join(contact_parts))
            contact_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in contact_para.runs:
                run.font.size = Pt(10)

        doc.add_paragraph()  # Spacer

        # Professional Summary
        doc.add_heading('PROFESSIONAL SUMMARY', level=2)
        summary_para = doc.add_paragraph(resume['summary'])
        summary_para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        # Skills
        if resume['skills']:
            doc.add_heading('TECHNICAL SKILLS', level=2)
            for category, skills in resume['skills'].items():
                if skills:
                    category_name = category.replace('_', ' ').title()
                    p = doc.add_paragraph()
                    p.add_run(f"{category_name}: ").bold = True
                    p.add_run(', '.join(skills))

        # Professional Experience
        if resume['experience']:
            doc.add_heading('PROFESSIONAL EXPERIENCE', level=2)
            for exp in resume['experience']:
                title_para = doc.add_paragraph()
                title_para.add_run(f"{exp.get('title', 'Position')}").bold = True
                title_para.add_run(f" | {exp.get('company', 'Company')}")

                date_para = doc.add_paragraph(
                    f"{exp.get('start_date', '')} - {exp.get('end_date', 'Present')}"
                )
                date_para.runs[0].font.italic = True

                if exp.get('description'):
                    doc.add_paragraph(exp['description'])

        # Projects
        if resume['projects']:
            doc.add_heading('PROJECTS', level=2)
            for project in resume['projects']:
                project_para = doc.add_paragraph()
                project_para.add_run(project['name']).bold = True

                if project.get('technologies'):
                    tech_para = doc.add_paragraph()
                    tech_para.add_run('Technologies: ').italic = True
                    tech_para.add_run(', '.join(project['technologies']))

                doc.add_paragraph(project['description'])

                if project.get('highlights'):
                    for highlight in project['highlights']:
                        doc.add_paragraph(highlight, style='List Bullet')

        # Achievements
        if resume['achievements']:
            doc.add_heading('KEY ACHIEVEMENTS', level=2)
            for achievement in resume['achievements']:
                doc.add_paragraph(achievement, style='List Bullet')

        # Education
        if resume['education']:
            doc.add_heading('EDUCATION', level=2)
            for edu in resume['education']:
                edu_para = doc.add_paragraph()
                edu_para.add_run(f"{edu.get('degree', 'Degree')}").bold = True
                edu_para.add_run(f" | {edu.get('school', 'Institution')}")
                if edu.get('year'):
                    doc.add_paragraph(f"Graduated: {edu['year']}")

        # Certifications
        if resume['certifications']:
            doc.add_heading('CERTIFICATIONS', level=2)
            for cert in resume['certifications']:
                doc.add_paragraph(cert, style='List Bullet')

        # Save document
        filepath = os.path.join(self.output_dir, filename)
        doc.save(filepath)
        return filepath

    def generate_cover_letter_docx(self, cover_letter: Dict[str, Any], filename: str) -> str:
        """Generate a .docx cover letter"""
        doc = Document()

        # Set margins
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
            section.left_margin = Inches(1)
            section.right_margin = Inches(1)

        # Header - Contact Info
        personal = cover_letter['personal_info']
        name_para = doc.add_paragraph(personal['name'])
        name_para.runs[0].font.size = Pt(14)
        name_para.runs[0].font.bold = True

        contact = personal.get('contact', {})
        if contact.get('email'):
            doc.add_paragraph(contact['email'])
        if contact.get('phone'):
            doc.add_paragraph(contact['phone'])

        doc.add_paragraph()  # Spacer
        doc.add_paragraph(cover_letter['date'])
        doc.add_paragraph()  # Spacer

        # Recipient
        doc.add_paragraph('Hiring Manager')
        doc.add_paragraph(cover_letter['company_name'])
        doc.add_paragraph()  # Spacer

        # Salutation
        doc.add_paragraph('Dear Hiring Manager,')
        doc.add_paragraph()  # Spacer

        # Body
        body = cover_letter['body']
        opening = doc.add_paragraph(body['opening'])
        opening.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        doc.add_paragraph()  # Spacer

        middle = doc.add_paragraph(body['middle'])
        middle.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        doc.add_paragraph()  # Spacer

        closing = doc.add_paragraph(body['closing'])
        closing.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        doc.add_paragraph()  # Spacer

        # Signature
        doc.add_paragraph('Sincerely,')
        doc.add_paragraph()  # Spacer
        sig_para = doc.add_paragraph(personal['name'])
        sig_para.runs[0].font.bold = True

        # Save document
        filepath = os.path.join(self.output_dir, filename)
        doc.save(filepath)
        return filepath

    def generate_resume_pdf(self, resume: Dict[str, Any], filename: str) -> str:
        """Generate a .pdf resume"""
        filepath = os.path.join(self.output_dir, filename)
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                                topMargin=0.5*inch, bottomMargin=0.5*inch,
                                leftMargin=0.75*inch, rightMargin=0.75*inch)

        styles = getSampleStyleSheet()
        story = []

        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=RGBColor(0, 51, 102),
            alignment=TA_CENTER,
            spaceAfter=6
        )

        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=RGBColor(0, 51, 102),
            spaceAfter=6,
            spaceBefore=12
        )

        # Name
        story.append(Paragraph(resume['personal_info']['name'], title_style))

        # Headline
        headline_style = ParagraphStyle('Headline', parent=styles['Normal'],
                                         fontSize=12, alignment=TA_CENTER,
                                         fontName='Times-Italic')
        story.append(Paragraph(resume['personal_info']['headline'], headline_style))

        # Contact
        contact = resume['personal_info']['contact']
        contact_parts = []
        if contact.get('email'):
            contact_parts.append(contact['email'])
        if contact.get('phone'):
            contact_parts.append(contact['phone'])

        if contact_parts:
            contact_style = ParagraphStyle('Contact', parent=styles['Normal'],
                                            fontSize=10, alignment=TA_CENTER)
            story.append(Paragraph(' | '.join(contact_parts), contact_style))

        story.append(Spacer(1, 0.2*inch))

        # Professional Summary
        story.append(Paragraph('PROFESSIONAL SUMMARY', heading_style))
        story.append(Paragraph(resume['summary'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))

        # Skills
        if resume['skills']:
            story.append(Paragraph('TECHNICAL SKILLS', heading_style))
            for category, skills in resume['skills'].items():
                if skills:
                    category_name = category.replace('_', ' ').title()
                    text = f"<b>{category_name}:</b> {', '.join(skills)}"
                    story.append(Paragraph(text, styles['Normal']))

        # Experience
        if resume['experience']:
            story.append(Paragraph('PROFESSIONAL EXPERIENCE', heading_style))
            for exp in resume['experience']:
                title_text = f"<b>{exp.get('title', 'Position')}</b> | {exp.get('company', 'Company')}"
                story.append(Paragraph(title_text, styles['Normal']))
                date_text = f"<i>{exp.get('start_date', '')} - {exp.get('end_date', 'Present')}</i>"
                story.append(Paragraph(date_text, styles['Normal']))
                if exp.get('description'):
                    story.append(Paragraph(exp['description'], styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

        # Projects
        if resume['projects']:
            story.append(Paragraph('PROJECTS', heading_style))
            for project in resume['projects']:
                story.append(Paragraph(f"<b>{project['name']}</b>", styles['Normal']))
                if project.get('technologies'):
                    tech_text = f"<i>Technologies:</i> {', '.join(project['technologies'])}"
                    story.append(Paragraph(tech_text, styles['Normal']))
                story.append(Paragraph(project['description'], styles['Normal']))
                story.append(Spacer(1, 0.1*inch))

        # Achievements
        if resume['achievements']:
            story.append(Paragraph('KEY ACHIEVEMENTS', heading_style))
            for achievement in resume['achievements']:
                story.append(Paragraph(f"• {achievement}", styles['Normal']))

        # Education
        if resume['education']:
            story.append(Paragraph('EDUCATION', heading_style))
            for edu in resume['education']:
                edu_text = f"<b>{edu.get('degree', 'Degree')}</b> | {edu.get('school', 'Institution')}"
                story.append(Paragraph(edu_text, styles['Normal']))
                if edu.get('year'):
                    story.append(Paragraph(f"Graduated: {edu['year']}", styles['Normal']))

        # Certifications
        if resume['certifications']:
            story.append(Paragraph('CERTIFICATIONS', heading_style))
            for cert in resume['certifications']:
                story.append(Paragraph(f"• {cert}", styles['Normal']))

        doc.build(story)
        return filepath

    def generate_cover_letter_pdf(self, cover_letter: Dict[str, Any], filename: str) -> str:
        """Generate a .pdf cover letter"""
        filepath = os.path.join(self.output_dir, filename)
        doc = SimpleDocTemplate(filepath, pagesize=letter,
                                topMargin=1*inch, bottomMargin=1*inch,
                                leftMargin=1*inch, rightMargin=1*inch)

        styles = getSampleStyleSheet()
        story = []

        # Header
        personal = cover_letter['personal_info']
        story.append(Paragraph(f"<b>{personal['name']}</b>", styles['Normal']))

        contact = personal.get('contact', {})
        if contact.get('email'):
            story.append(Paragraph(contact['email'], styles['Normal']))
        if contact.get('phone'):
            story.append(Paragraph(contact['phone'], styles['Normal']))

        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(cover_letter['date'], styles['Normal']))
        story.append(Spacer(1, 0.2*inch))

        # Recipient
        story.append(Paragraph('Hiring Manager', styles['Normal']))
        story.append(Paragraph(cover_letter['company_name'], styles['Normal']))
        story.append(Spacer(1, 0.2*inch))

        # Salutation
        story.append(Paragraph('Dear Hiring Manager,', styles['Normal']))
        story.append(Spacer(1, 0.1*inch))

        # Body
        body = cover_letter['body']
        story.append(Paragraph(body['opening'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(body['middle'], styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        story.append(Paragraph(body['closing'], styles['Normal']))
        story.append(Spacer(1, 0.2*inch))

        # Signature
        story.append(Paragraph('Sincerely,', styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(f"<b>{personal['name']}</b>", styles['Normal']))

        doc.build(story)
        return filepath
