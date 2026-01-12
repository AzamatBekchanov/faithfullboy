from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Frame, PageTemplate, KeepTogether
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.pdfgen import canvas as pdf_canvas
from reportlab.platypus import BaseDocTemplate, PageTemplate as PT, Frame, FrameBreak
import io
from typing import Dict

def add_watermark_to_pdf(pdf_bytes: bytes, watermark_text: str = "Resume AI Demo") -> bytes:
    """Add watermark overlay to PDF"""
    try:
        from PyPDF2 import PdfReader, PdfWriter
        from reportlab.pdfgen import canvas as pdf_canvas_watermark
        
        packet = io.BytesIO()
        can = pdf_canvas_watermark.Canvas(packet, pagesize=A4)
        can.setFont("Helvetica", 60)
        can.setFillColorRGB(0.5, 0.5, 0.5, alpha=0.3)
        can.saveState()
        can.translate(A4[0]/2, A4[1]/2)
        can.rotate(45)
        can.drawCentredString(0, 0, watermark_text)
        can.restoreState()
        can.save()
        packet.seek(0)
        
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
        return pdf_bytes

class TwoColumnTemplate(BaseDocTemplate):
    """Custom template for two-column resume"""
    
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, **kw)
        
        # Sidebar width (left column)
        sidebar_width = 7*cm
        sidebar_margin = 0.8*cm
        
        # Main content area (right column)
        main_left = sidebar_width + 1*cm
        main_width = A4[0] - main_left - 1.5*cm
        
        # Create frames for two columns
        sidebar_frame = Frame(
            sidebar_margin, 
            2*cm, 
            sidebar_width - 2*sidebar_margin, 
            A4[1] - 7*cm,
            id='sidebar',
            showBoundary=0,
            leftPadding=0,
            rightPadding=0,
            topPadding=0,
            bottomPadding=0
        )
        
        main_frame = Frame(
            main_left,
            2*cm,
            main_width,
            A4[1] - 3.5*cm,
            id='main',
            showBoundary=0
        )
        
        # Page template with custom background
        page_template = PT(
            id='TwoColumn',
            frames=[sidebar_frame, main_frame],
            onPage=self.add_page_decorations
        )
        
        self.addPageTemplates([page_template])
    
    def add_page_decorations(self, canvas_obj, doc):
        """Add background decorations"""
        canvas_obj.saveState()
        
        # Left sidebar - deep blue background
        sidebar_width = 7*cm
        canvas_obj.setFillColor(colors.HexColor('#1F4E79'))
        canvas_obj.rect(0, 0, sidebar_width, A4[1], fill=1, stroke=0)
        
        # Curved wave at bottom of sidebar header (decorative)
        p = canvas_obj.beginPath()
        p.moveTo(0, A4[1] - 6*cm)
        p.curveTo(sidebar_width/3, A4[1] - 6.5*cm,
                  2*sidebar_width/3, A4[1] - 5.5*cm,
                  sidebar_width, A4[1] - 6*cm)
        p.lineTo(sidebar_width, A4[1])
        p.lineTo(0, A4[1])
        p.close()
        canvas_obj.setFillColor(colors.HexColor('#2B5F8D'))
        canvas_obj.drawPath(p, fill=1, stroke=0)
        
        # Header area in sidebar
        canvas_obj.setFont("Helvetica-Bold", 24)
        canvas_obj.setFillColor(colors.white)
        
        canvas_obj.restoreState()

def generate_resume_pdf_v2(resume_data: Dict, add_watermark: bool = True) -> bytes:
    """Generate professional two-column Uzbek resume PDF matching the template"""
    buffer = io.BytesIO()
    
    # Create custom template
    doc = TwoColumnTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.5*cm,
        leftMargin=0,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # Styles
    styles = {}
    
    # Name style (in sidebar header)
    styles['name'] = ParagraphStyle(
        'Name',
        fontName='Helvetica-Bold',
        fontSize=26,
        textColor=colors.white,
        alignment=TA_CENTER,
        leading=30,
        spaceAfter=6
    )
    
    # Title/Profession style
    styles['title'] = ParagraphStyle(
        'Title',
        fontName='Helvetica',
        fontSize=14,
        textColor=colors.HexColor('#E0E7FF'),
        alignment=TA_CENTER,
        leading=18,
        spaceAfter=20
    )
    
    # Sidebar section header
    styles['sidebar_header'] = ParagraphStyle(
        'SidebarHeader',
        fontName='Helvetica-Bold',
        fontSize=16,
        textColor=colors.white,
        leading=20,
        spaceAfter=10,
        spaceBefore=15
    )
    
    # Sidebar text
    styles['sidebar_text'] = ParagraphStyle(
        'SidebarText',
        fontName='Helvetica',
        fontSize=10,
        textColor=colors.white,
        leading=14,
        spaceAfter=6
    )
    
    # Main section header (blue)
    styles['section_header'] = ParagraphStyle(
        'SectionHeader',
        fontName='Helvetica-Bold',
        fontSize=18,
        textColor=colors.HexColor('#1F4E79'),
        leading=22,
        spaceAfter=8,
        spaceBefore=12
    )
    
    # Main content text
    styles['body'] = ParagraphStyle(
        'Body',
        fontName='Helvetica',
        fontSize=11,
        textColor=colors.HexColor('#1E293B'),
        leading=16,
        alignment=TA_JUSTIFY,
        spaceAfter=6
    )
    
    # Job title style
    styles['job_title'] = ParagraphStyle(
        'JobTitle',
        fontName='Helvetica-Bold',
        fontSize=13,
        textColor=colors.HexColor('#1F4E79'),
        leading=16,
        spaceAfter=4
    )
    
    # Company/Institution style
    styles['company'] = ParagraphStyle(
        'Company',
        fontName='Helvetica',
        fontSize=11,
        textColor=colors.HexColor('#4A5568'),
        leading=14,
        spaceAfter=8
    )
    
    # Bullet point style
    styles['bullet'] = ParagraphStyle(
        'Bullet',
        fontName='Helvetica',
        fontSize=10,
        textColor=colors.HexColor('#1E293B'),
        leading=14,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=4
    )
    
    # Build story for sidebar and main content
    story = []
    
    # ========== SIDEBAR CONTENT ==========
    # Name (at top of sidebar)
    story.append(Paragraph(resume_data.get('full_name', ''), styles['name']))
    
    # Profession/Title
    story.append(Paragraph(resume_data.get('profession', ''), styles['title']))
    
    story.append(Spacer(1, 0.5*cm))
    
    # Personal Details section
    story.append(Paragraph("Shaxsiy ma'lumotlar", styles['sidebar_header']))
    
    # Add contact info with icons (using symbols)
    story.append(Paragraph(f"👤 {resume_data.get('full_name', '')}", styles['sidebar_text']))
    story.append(Paragraph(f"📧 {resume_data.get('email', '')}", styles['sidebar_text']))
    story.append(Paragraph(f"📞 {resume_data.get('phone', '')}", styles['sidebar_text']))
    
    story.append(Spacer(1, 0.5*cm))
    
    # Languages in sidebar
    story.append(Paragraph("🌐 Tillar", styles['sidebar_header']))
    languages_text = resume_data.get('languages', '')
    lang_lines = [l.strip() for l in languages_text.split('\n') if l.strip()]
    for lang in lang_lines[:4]:  # Limit to 4 for sidebar
        if lang.startswith('-'):
            lang = lang[1:].strip()
        story.append(Paragraph(f"• {lang}", styles['sidebar_text']))
    
    # Frame break - move to main content area
    story.append(FrameBreak())
    
    # ========== MAIN CONTENT AREA ==========
    
    # Check if we have AI-enhanced content
    ai_enhanced = resume_data.get('ai_enhanced')
    
    if ai_enhanced:
        # Profile/Professional Summary
        story.append(Paragraph("Profil", styles['section_header']))
        
        # Parse AI content
        ai_lines = ai_enhanced.split('\n')
        current_section = None
        section_content = []
        
        for line in ai_lines:
            line = line.strip()
            if not line:
                continue
            
            # Detect section headers
            is_header = any(keyword in line.upper() for keyword in [
                'PROFESSIONAL SUMMARY', 'PROFIL', 'XULOSA',
                'KO\'NIKMALAR', 'SKILLS',
                'ISH TAJRIBASI', 'EXPERIENCE', 'TAJRIBA',
                'TA\'LIM', 'EDUCATION',
                'TILLAR', 'LANGUAGES',
                'QO\'SHIMCHA', 'ADDITIONAL'
            ])
            
            if is_header:
                # Save previous section
                if current_section and section_content:
                    story.append(Paragraph(current_section, styles['section_header']))
                    for content_line in section_content:
                        if content_line.startswith('-') or content_line.startswith('•'):
                            story.append(Paragraph(f"• {content_line[1:].strip()}", styles['bullet']))
                        else:
                            story.append(Paragraph(content_line, styles['body']))
                    story.append(Spacer(1, 0.3*cm))
                    section_content = []
                
                # Map to Uzbek section names
                if 'PROFESSIONAL SUMMARY' in line.upper() or 'PROFIL' in line.upper():
                    current_section = "Profil"
                elif 'KO\'NIKMALAR' in line.upper() or 'SKILLS' in line.upper():
                    current_section = "Ko'nikmalar"
                elif 'ISH TAJRIBASI' in line.upper() or 'EXPERIENCE' in line.upper():
                    current_section = "Ish tajribasi"
                elif 'TA\'LIM' in line.upper() or 'EDUCATION' in line.upper():
                    current_section = "Ta'lim"
                elif 'QO\'SHIMCHA' in line.upper():
                    current_section = "Qo'shimcha ma'lumot"
                else:
                    current_section = line
            else:
                section_content.append(line)
        
        # Add last section
        if current_section and section_content:
            story.append(Paragraph(current_section, styles['section_header']))
            for content_line in section_content:
                if content_line.startswith('-') or content_line.startswith('•'):
                    story.append(Paragraph(f"• {content_line[1:].strip()}", styles['bullet']))
                else:
                    story.append(Paragraph(content_line, styles['body']))
    
    else:
        # Fallback to original format
        # Profile section
        story.append(Paragraph("Profil", styles['section_header']))
        story.append(Paragraph(
            f"Tajribali {resume_data.get('profession', '')} professional. "
            f"Ko'p yillik tajriba va kuchli ko'nikmalar bilan kompaniyangizga qiymat qo'shishga tayyorman.",
            styles['body']
        ))
        story.append(Spacer(1, 0.3*cm))
        
        # Experience
        story.append(Paragraph("Ish tajribasi", styles['section_header']))
        exp_text = resume_data.get('experience', '')
        exp_lines = exp_text.split('\n')
        for line in exp_lines:
            if line.strip():
                story.append(Paragraph(line.strip(), styles['body']))
        story.append(Spacer(1, 0.3*cm))
        
        # Education
        story.append(Paragraph("Ta'lim", styles['section_header']))
        edu_text = resume_data.get('education', '')
        edu_lines = edu_text.split('\n')
        for line in edu_lines:
            if line.strip():
                story.append(Paragraph(line.strip(), styles['body']))
        story.append(Spacer(1, 0.3*cm))
        
        # Skills
        story.append(Paragraph("Ko'nikmalar", styles['section_header']))
        skills_text = resume_data.get('skills', '')
        skill_lines = [s.strip() for s in skills_text.split('\n') if s.strip()]
        for skill in skill_lines:
            if skill.startswith('-'):
                skill = skill[1:].strip()
            story.append(Paragraph(f"• {skill}", styles['bullet']))
    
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
    
    return pdf_bytes


# For backward compatibility
def generate_resume_pdf(resume_data: Dict, add_watermark: bool = True) -> bytes:
    """Wrapper function that calls the new v2 generator"""
    return generate_resume_pdf_v2(resume_data, add_watermark)
