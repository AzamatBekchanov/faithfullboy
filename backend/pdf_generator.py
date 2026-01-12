from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image as PILImage, ImageDraw, ImageFont
import io
from typing import Dict
import os

def create_header_background(canvas_obj, doc):
    """Create modern header background"""
    # Top accent bar
    canvas_obj.setFillColor(colors.HexColor('#2563EB'))
    canvas_obj.rect(0, A4[1] - 1.5*cm, A4[0], 1.5*cm, fill=1, stroke=0)
    
    # Decorative corner
    canvas_obj.setFillColor(colors.HexColor('#1E40AF'))
    canvas_obj.rect(0, A4[1] - 3*cm, 0.5*cm, 1.5*cm, fill=1, stroke=0)

def add_watermark_to_pdf(pdf_bytes: bytes, watermark_text: str = "Resume AI Demo") -> bytes:
    """Add watermark overlay to PDF using PIL"""
    from reportlab.pdfgen import canvas
    from PyPDF2 import PdfReader, PdfWriter
    import io
    
    try:
        # Create watermark
        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)
        can.setFont("Helvetica", 60)
        can.setFillColorRGB(0.5, 0.5, 0.5, alpha=0.3)
        can.saveState()
        can.translate(A4[0]/2, A4[1]/2)
        can.rotate(45)
        can.drawCentredString(0, 0, watermark_text)
        can.restoreState()
        can.save()
        packet.seek(0)
        
        # Merge watermark with original PDF
        watermark_pdf = PdfReader(packet)
        original_pdf = PdfReader(io.BytesIO(pdf_bytes))
        output = PdfWriter()
        
        for page_num in range(len(original_pdf.pages)):
            page = original_pdf.pages[page_num]
            page.merge_page(watermark_pdf.pages[0])
            output.add_page(page)
        
        output_buffer = io.BytesIO()
        output.write(output_buffer)
        output_buffer.seek(0)
        return output_buffer.read()
    except:
        # If watermark fails, return original PDF
        return pdf_bytes

def generate_resume_pdf(resume_data: Dict, add_watermark: bool = True) -> bytes:
    """Generate professional Uzbek resume PDF"""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, 
                           rightMargin=2*cm, leftMargin=2*cm,
                           topMargin=2*cm, bottomMargin=2*cm)
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2563EB'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        leading=16,
        textColor=colors.HexColor('#1E293B'),
        fontName='Helvetica'
    )
    
    # Name
    name = Paragraph(resume_data.get('full_name', ''), title_style)
    story.append(name)
    story.append(Spacer(1, 0.3*cm))
    
    # Contact info
    contact = f"<b>Telefon:</b> {resume_data.get('phone', '')} | "
    contact += f"<b>Email:</b> {resume_data.get('email', '')}"
    story.append(Paragraph(contact, body_style))
    story.append(Spacer(1, 0.5*cm))
    
    # Profession
    story.append(Paragraph("Kasbi", heading_style))
    story.append(Paragraph(resume_data.get('profession', ''), body_style))
    story.append(Spacer(1, 0.3*cm))
    
    # Skills
    story.append(Paragraph("Ko'nikmalar", heading_style))
    skills_text = resume_data.get('skills', '').replace('\n', '<br/>')
    story.append(Paragraph(skills_text, body_style))
    story.append(Spacer(1, 0.3*cm))
    
    # Experience
    story.append(Paragraph("Ish tajribasi", heading_style))
    experience_text = resume_data.get('experience', '').replace('\n', '<br/>')
    story.append(Paragraph(experience_text, body_style))
    story.append(Spacer(1, 0.3*cm))
    
    # Education
    story.append(Paragraph("Ta'lim", heading_style))
    education_text = resume_data.get('education', '').replace('\n', '<br/>')
    story.append(Paragraph(education_text, body_style))
    story.append(Spacer(1, 0.3*cm))
    
    # Languages
    story.append(Paragraph("Tillar", heading_style))
    languages_text = resume_data.get('languages', '').replace('\n', '<br/>')
    story.append(Paragraph(languages_text, body_style))
    
    # Additional
    if resume_data.get('additional'):
        story.append(Spacer(1, 0.3*cm))
        story.append(Paragraph("Qo'shimcha ma'lumot", heading_style))
        additional_text = resume_data.get('additional', '').replace('\n', '<br/>')
        story.append(Paragraph(additional_text, body_style))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    pdf_bytes = buffer.read()
    
    # Add watermark if needed
    if add_watermark:
        try:
            pdf_bytes = add_watermark_to_pdf(pdf_bytes, "Resume AI Demo")
        except Exception as e:
            print(f"Watermark error: {e}")
            # Continue without watermark
    
    return pdf_bytes