from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas as pdf_canvas
from reportlab.lib import colors
from PIL import Image, ImageDraw, ImageOps
import io
from typing import Dict
import base64
import os

def create_circular_image(image_data: str, size: int = 400) -> bytes:
    """Create circular profile image from base64 data"""
    try:
        # Extract base64 data
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        image_bytes = base64.b64decode(image_data)
        img = Image.open(io.BytesIO(image_bytes))
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize to square
        img = ImageOps.fit(img, (size, size), Image.Resampling.LANCZOS)
        
        # Create circular mask
        mask = Image.new('L', (size, size), 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size, size), fill=255)
        
        # Apply mask
        output = Image.new('RGB', (size, size), (255, 255, 255))
        output.paste(img, (0, 0))
        output.putalpha(mask)
        
        # Convert to bytes
        buffer = io.BytesIO()
        output.save(buffer, format='PNG')
        buffer.seek(0)
        return buffer.read()
    except Exception as e:
        print(f"Error creating circular image: {e}")
        return None

def add_watermark_to_pdf_creative(pdf_bytes: bytes, watermark_text: str = "Resume AI Demo") -> bytes:
    """Add watermark to PDF"""
    try:
        from PyPDF2 import PdfReader, PdfWriter
        
        packet = io.BytesIO()
        can = pdf_canvas.Canvas(packet, pagesize=A4)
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

def generate_creative_resume_pdf(resume_data: Dict, add_watermark: bool = True) -> bytes:
    """Generate creative resume PDF matching the template"""
    buffer = io.BytesIO()
    c = pdf_canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    
    # ============ BACKGROUND ============
    # Gradient background (teal to light blue)
    c.setFillColor(colors.HexColor('#4ECDC4'))  # Teal
    c.rect(0, 0, width, height, fill=1, stroke=0)
    
    # Lighter overlay on right
    c.setFillColorRGB(1, 1, 1, alpha=0.1)
    c.rect(width*0.35, 0, width*0.65, height, fill=1, stroke=0)
    
    # ============ LEFT SECTION (Photo Area) ============
    left_margin = 2*cm
    photo_y = height - 8*cm
    
    # Add photo if available
    photo_data = resume_data.get('photo')
    if photo_data:
        try:
            circular_image = create_circular_image(photo_data, 300)
            if circular_image:
                # Save temp image
                temp_img_path = '/tmp/profile_photo.png'
                with open(temp_img_path, 'wb') as f:
                    f.write(circular_image)
                
                # Draw circular photo
                photo_size = 5*cm
                c.drawImage(temp_img_path, left_margin + 0.5*cm, photo_y, 
                           width=photo_size, height=photo_size, mask='auto')
                
                # Clean up
                if os.path.exists(temp_img_path):
                    os.remove(temp_img_path)
        except Exception as e:
            print(f"Error adding photo: {e}")
    
    # ============ RIGHT SECTION (Content) ============
    right_start = width * 0.40
    content_width = width - right_start - 2*cm
    y_position = height - 3*cm
    
    # Name (Large, bold)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 36)
    name = resume_data.get('full_name', '')
    c.drawString(right_start, y_position, name)
    y_position -= 1.2*cm
    
    # Profession
    c.setFont("Helvetica", 18)
    c.setFillColor(colors.HexColor('#E0F7FA'))  # Light cyan
    profession = resume_data.get('profession', '')
    c.drawString(right_start, y_position, profession)
    y_position -= 2*cm
    
    # Contact Info
    c.setFont("Helvetica", 11)
    c.setFillColor(colors.white)
    
    phone = resume_data.get('phone', '')
    email = resume_data.get('email', '')
    
    c.drawString(right_start, y_position, f"📞 {phone}")
    y_position -= 0.6*cm
    c.drawString(right_start, y_position, f"📧 {email}")
    y_position -= 1.5*cm
    
    # Get AI enhanced content or original
    ai_content = resume_data.get('ai_enhanced')
    
    if ai_content:
        # Parse AI content
        lines = ai_content.split('\n')
        current_section = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check if section header
            is_header = any(keyword in line.upper() for keyword in [
                'PROFIL', 'KO\'NIKMALAR', 'ISH TAJRIBASI', 'TA\'LIM', 'TILLAR'
            ])
            
            if is_header:
                # Section header
                y_position -= 0.8*cm
                c.setFont("Helvetica-Bold", 14)
                c.setFillColor(colors.white)
                c.drawString(right_start, y_position, line.upper())
                y_position -= 0.7*cm
                current_section = line
            else:
                # Content
                c.setFont("Helvetica", 10)
                c.setFillColor(colors.HexColor('#E0F7FA'))
                
                # Word wrap
                words = line.split()
                current_line = ""
                for word in words:
                    test_line = current_line + " " + word if current_line else word
                    if c.stringWidth(test_line, "Helvetica", 10) < content_width:
                        current_line = test_line
                    else:
                        if current_line:
                            c.drawString(right_start, y_position, current_line)
                            y_position -= 0.5*cm
                        current_line = word
                
                if current_line:
                    c.drawString(right_start, y_position, current_line)
                    y_position -= 0.5*cm
                
                if y_position < 3*cm:
                    break
    else:
        # Fallback - show basic info
        # Skills
        c.setFont("Helvetica-Bold", 14)
        c.setFillColor(colors.white)
        c.drawString(right_start, y_position, "KO'NIKMALAR")
        y_position -= 0.7*cm
        
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.HexColor('#E0F7FA'))
        skills = resume_data.get('skills', '').split('\n')
        for skill in skills[:5]:
            if skill.strip():
                skill_text = skill.strip()
                if skill_text.startswith('-'):
                    skill_text = skill_text[1:].strip()
                c.drawString(right_start, y_position, f"• {skill_text}")
                y_position -= 0.5*cm
        
        y_position -= 0.8*cm
        
        # Experience
        c.setFont("Helvetica-Bold", 14)
        c.setFillColor(colors.white)
        c.drawString(right_start, y_position, "ISH TAJRIBASI")
        y_position -= 0.7*cm
        
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.HexColor('#E0F7FA'))
        experience = resume_data.get('experience', '')
        exp_lines = experience.split('\n')[:3]
        for exp_line in exp_lines:
            if exp_line.strip() and y_position > 3*cm:
                c.drawString(right_start, y_position, exp_line.strip())
                y_position -= 0.5*cm
    
    # Save PDF
    c.save()
    buffer.seek(0)
    pdf_bytes = buffer.read()
    
    # Add watermark if needed
    if add_watermark:
        try:
            pdf_bytes = add_watermark_to_pdf_creative(pdf_bytes, "Resume AI Demo")
        except Exception as e:
            print(f"Watermark error: {e}")
    
    return pdf_bytes

# Main function for compatibility
def generate_resume_pdf(resume_data: Dict, add_watermark: bool = True) -> bytes:
    """Wrapper function - uses creative template"""
    return generate_creative_resume_pdf(resume_data, add_watermark)
