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
    """Create modern two-column header background matching the template"""
    # Left sidebar - deep blue background
    sidebar_width = 210  # 7cm ~ 30% of A4 width
    canvas_obj.setFillColor(colors.HexColor('#1F4E79'))
    canvas_obj.rect(0, 0, sidebar_width, A4[1], fill=1, stroke=0)
    
    # Curved wave at bottom of sidebar header
    from reportlab.lib.units import inch
    p = canvas_obj.beginPath()
    p.moveTo(0, A4[1] - 4.5*cm)
    # Create wave curve
    p.curveTo(sidebar_width/3, A4[1] - 5*cm, 
              2*sidebar_width/3, A4[1] - 4*cm,
              sidebar_width, A4[1] - 4.5*cm)
    p.lineTo(sidebar_width, A4[1])
    p.lineTo(0, A4[1])
    p.close()
    canvas_obj.setFillColor(colors.HexColor('#2B5F8D'))
    canvas_obj.drawPath(p, fill=1, stroke=0)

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
    """Generate modern, professional Uzbek resume PDF with AI-enhanced content"""
    buffer = io.BytesIO()
    
    # Create PDF with custom page template
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=1.5*cm, 
        leftMargin=1.5*cm,
        topMargin=3.5*cm, 
        bottomMargin=2*cm
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # ============ CUSTOM STYLES ============
    
    # Name style (large, bold)
    name_style = ParagraphStyle(
        'ModernName',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.white,
        spaceAfter=8,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        leading=32
    )
    
    # Profession style
    profession_style = ParagraphStyle(
        'ModernProfession',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#E0E7FF'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica',
        leading=18
    )
    
    # Contact style
    contact_style = ParagraphStyle(
        'ContactInfo',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.white,
        alignment=TA_CENTER,
        fontName='Helvetica',
        leading=14
    )
    
    # Section heading style with blue background
    section_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.white,
        spaceBefore=16,
        spaceAfter=12,
        fontName='Helvetica-Bold',
        leading=20,
        backColor=colors.HexColor('#2563EB'),
        leftIndent=12,
        rightIndent=12
    )
    
    # Content style
    content_style = ParagraphStyle(
        'ModernContent',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#1E293B'),
        leading=18,
        fontName='Helvetica',
        alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    
    # Bullet point style
    bullet_style = ParagraphStyle(
        'BulletPoint',
        parent=content_style,
        leftIndent=20,
        bulletIndent=10,
        spaceAfter=6
    )
    
    # ============ HEADER SECTION ============
    # Name
    name = Paragraph(resume_data.get('full_name', ''), name_style)
    story.append(name)
    
    # Profession
    profession = Paragraph(resume_data.get('profession', ''), profession_style)
    story.append(profession)
    
    # Contact info
    contact = f"{resume_data.get('phone', '')} • {resume_data.get('email', '')}"
    story.append(Paragraph(contact, contact_style))
    story.append(Spacer(1, 0.8*cm))
    
    # ============ AI ENHANCED CONTENT ============
    # Check if we have AI-enhanced content
    ai_enhanced = resume_data.get('ai_enhanced')
    
    if ai_enhanced:
        # Use AI-enhanced professional content
        # Parse and format the AI content
        ai_lines = ai_enhanced.split('\n')
        
        current_section = None
        section_content = []
        
        for line in ai_lines:
            line = line.strip()
            if not line:
                continue
            
            # Detect section headers (usually in CAPS or with colons)
            if any(keyword in line.upper() for keyword in ['PROFESSIONAL SUMMARY', 'KO\'NIKMALAR', 'SKILLS', 'ISH TAJRIBASI', 'EXPERIENCE', 'TA\'LIM', 'EDUCATION', 'TILLAR', 'LANGUAGES', 'QO\'SHIMCHA']):
                # Save previous section
                if current_section and section_content:
                    story.append(Paragraph(current_section, section_style))
                    for content_line in section_content:
                        if content_line.startswith('-') or content_line.startswith('•'):
                            story.append(Paragraph(f"• {content_line[1:].strip()}", bullet_style))
                        else:
                            story.append(Paragraph(content_line, content_style))
                    story.append(Spacer(1, 0.3*cm))
                    section_content = []
                
                # Set new section with emoji
                if 'PROFESSIONAL SUMMARY' in line.upper() or 'XULOSA' in line.upper():
                    current_section = "👤 PROFESSIONAL SUMMARY"
                elif 'KO\'NIKMALAR' in line.upper() or 'SKILLS' in line.upper():
                    current_section = "💼 KO'NIKMALAR"
                elif 'ISH TAJRIBASI' in line.upper() or 'EXPERIENCE' in line.upper():
                    current_section = "🏢 ISH TAJRIBASI"
                elif 'TA\'LIM' in line.upper() or 'EDUCATION' in line.upper():
                    current_section = "🎓 TA'LIM"
                elif 'TILLAR' in line.upper() or 'LANGUAGES' in line.upper():
                    current_section = "🌐 TILLAR"
                elif 'QO\'SHIMCHA' in line.upper() or 'ADDITIONAL' in line.upper():
                    current_section = "➕ QO'SHIMCHA MA'LUMOT"
                else:
                    current_section = line
            else:
                # Add to current section content
                section_content.append(line)
        
        # Add last section
        if current_section and section_content:
            story.append(Paragraph(current_section, section_style))
            for content_line in section_content:
                if content_line.startswith('-') or content_line.startswith('•'):
                    story.append(Paragraph(f"• {content_line[1:].strip()}", bullet_style))
                else:
                    story.append(Paragraph(content_line, content_style))
    
    else:
        # Fallback to original format if no AI content
        # ============ SKILLS SECTION ============
        story.append(Paragraph("💼 KO'NIKMALAR", section_style))
        
        skills_text = resume_data.get('skills', '')
        skills_list = [s.strip() for s in skills_text.split('\n') if s.strip()]
        for skill in skills_list:
            if skill.startswith('-'):
                skill = skill[1:].strip()
            story.append(Paragraph(f"• {skill}", bullet_style))
        
        story.append(Spacer(1, 0.4*cm))
        
        # ============ EXPERIENCE SECTION ============
        story.append(Paragraph("🏢 ISH TAJRIBASI", section_style))
        
        experience_text = resume_data.get('experience', '').replace('\n', '<br/>')
        story.append(Paragraph(experience_text, content_style))
        story.append(Spacer(1, 0.4*cm))
        
        # ============ EDUCATION SECTION ============
        story.append(Paragraph("🎓 TA'LIM", section_style))
        
        education_text = resume_data.get('education', '').replace('\n', '<br/>')
        story.append(Paragraph(education_text, content_style))
        story.append(Spacer(1, 0.4*cm))
        
        # ============ LANGUAGES SECTION ============
        story.append(Paragraph("🌐 TILLAR", section_style))
        
        languages_text = resume_data.get('languages', '')
        languages_list = [l.strip() for l in languages_text.split('\n') if l.strip()]
        for lang in languages_list:
            if lang.startswith('-'):
                lang = lang[1:].strip()
            story.append(Paragraph(f"• {lang}", bullet_style))
        
        # ============ ADDITIONAL INFO ============
        if resume_data.get('additional'):
            story.append(Spacer(1, 0.4*cm))
            story.append(Paragraph("➕ QO'SHIMCHA MA'LUMOT", section_style))
            additional_text = resume_data.get('additional', '').replace('\n', '<br/>')
            story.append(Paragraph(additional_text, content_style))
    
    # Footer spacer
    story.append(Spacer(1, 1*cm))
    
    # ============ BUILD PDF ============
    def add_page_decorations(canvas_obj, doc):
        canvas_obj.saveState()
        create_header_background(canvas_obj, doc)
        canvas_obj.restoreState()
    
    doc.build(story, onFirstPage=add_page_decorations, onLaterPages=add_page_decorations)
    buffer.seek(0)
    pdf_bytes = buffer.read()
    
    # Add watermark if needed
    if add_watermark:
        try:
            pdf_bytes = add_watermark_to_pdf(pdf_bytes, "Resume AI Demo")
        except Exception as e:
            print(f"Watermark error: {e}")
    
    return pdf_bytes