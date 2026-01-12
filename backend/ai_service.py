from emergentintegrations.llm.chat import LlmChat, UserMessage
import os
from dotenv import load_dotenv

load_dotenv()

async def generate_resume_content(resume_data: dict) -> str:
    """Generate professional resume content using AI in Uzbek"""
    
    api_key = os.getenv('EMERGENT_LLM_KEY')
    if not api_key:
        raise ValueError("API key topilmadi")
    
    # Create prompt for resume generation
    prompt = f"""
Siz professional resume yozuvchisiz. Quyidagi ma'lumotlar asosida o'zbek tilida professional, zamonaviy va ATS-friendly resume matni yarating.

Ma'lumotlar:
- To'liq ism: {resume_data.get('full_name', '')}
- Telefon: {resume_data.get('phone', '')}
- Email: {resume_data.get('email', '')}
- Kasbi: {resume_data.get('profession', '')}
- Ko'nikmalar: {resume_data.get('skills', '')}
- Ish tajribasi: {resume_data.get('experience', '')}
- Ta'lim: {resume_data.get('education', '')}
- Tillar: {resume_data.get('languages', '')}
{f"- Qo'shimcha: {resume_data.get('additional', '')}" if resume_data.get('additional') else ''}

Qoidalar:
1. Resume professional va aniq bo'lishi kerak
2. O'zbek tilida yozing
3. Har bir bo'limni aniq ajrating
4. Ko'nikmalarn va tajribalarni to'g'ri formatlang
5. Resume ishga qabul qiluvchilar uchun tushunarli bo'lishi kerak

Resume strukturasi:
- Shaxsiy ma'lumotlar
- Kasbi
- Ko'nikmalar
- Ish tajribasi
- Ta'lim
- Tillar
- Qo'shimcha ma'lumot (agar mavjud bo'lsa)

Faqat resume matnini qaytaring, boshqa hech narsa kerak emas.
"""
    
    chat = LlmChat(
        api_key=api_key,
        session_id=f"resume_{resume_data.get('full_name', 'user')}",
        system_message="Siz professional resume yozuvchisiz. O'zbek tilida professional resume yaratish mutaxassisisiz."
    )
    
    chat.with_model("openai", "gpt-5.2")
    
    user_message = UserMessage(text=prompt)
    response = await chat.send_message(user_message)
    
    return response