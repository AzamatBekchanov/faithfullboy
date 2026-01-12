from emergentintegrations.llm.chat import LlmChat, UserMessage
import os
from dotenv import load_dotenv

load_dotenv()

async def generate_resume_content(resume_data: dict) -> str:
    """Generate professional, template-structured resume content in Uzbek"""
    
    api_key = os.getenv('EMERGENT_LLM_KEY')
    if not api_key:
        raise ValueError("API key topilmadi")
    
    # Prepare data
    additional_info = resume_data.get('additional', '')
    additional_section = f"• QO'SHIMCHA MA'LUMOT:\n{additional_info}" if additional_info else ""
    
    # Create structured prompt matching the template exactly
    prompt = f"""Siz professional HR mutaxassis va resume yozuvchisiz. Sizning vazifangiz - berilgan ma'lumotlarni professional formatda qayta yozish.

MUHIM QOIDALAR:
1. Faqat oddiy matn yozing - hech qanday markdown, ** bold **, __ italic __ yoki boshqa formatting belgilari ishlatmang
2. Har bir bo'limni aniq sarlavha bilan boshlang
3. Professional va to'g'ridan-to'g'ri yozing
4. Ortiqcha belgilar, emoji, yulduzcha ishlatmang

BERILGAN MA'LUMOTLAR:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ISM: {resume_data.get('full_name', '')}
TELEFON: {resume_data.get('phone', '')}
EMAIL: {resume_data.get('email', '')}
KASBI: {resume_data.get('profession', '')}

KO'NIKMALAR:
{resume_data.get('skills', '')}

ISH TAJRIBASI:
{resume_data.get('experience', '')}

TA'LIM:
{resume_data.get('education', '')}

TILLAR:
{resume_data.get('languages', '')}

{additional_section}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

VAZIFA: Quyidagi FORMAT'da AYNAN professional resume yozing. Har bir bo'limni to'liq va batafsil yozing.

FORMAT (aynan shu tartibda):

PROFIL
(3-4 jumlada hodimning asosiy kuchli tomonlari, tajribasi va kompaniyaga qanday foyda keltirishini yozing. Oddiy, aniq matn.)

KO'NIKMALAR
(Har bir ko'nikmani yangi qatordan yozing. Har birini qisqacha tavsiflab, malaka darajasini ko'rsating.)
- Ko'nikma 1: tavsif va daraja
- Ko'nikma 2: tavsif va daraja
- Ko'nikma 3: tavsif va daraja
(5-8 ta eng muhim ko'nikmani yozing)

ISH TAJRIBASI
(Har bir lavozim uchun:)
Lavozim nomi va kompaniya
Ishlagan yillar
- Birinchi yutuq yoki mas'uliyat (raqamlar bilan agar mumkin bo'lsa)
- Ikkinchi yutuq yoki mas'uliyat
- Uchinchi yutuq yoki mas'uliyat

TA'LIM
Diplom/Daraja nomi
Muassasa nomi
Bitirgan yil
(Agar bir nechta ta'lim bo'lsa, har birini alohida yozing)

QO'SHIMCHA MA'LUMOT
(Agar qo'shimcha ma'lumot mavjud bo'lsa:)
- Sertifikatlar
- Mukofotlar
- Boshqa muhim ma'lumotlar

ESLATMA:
- Hech qanday ** bold ** yoki __ italic __ ishlatmang
- Faqat oddiy matn
- Har bir bo'lim sarlavhasini KATTA HARFLAR bilan yozing
- Bullet point uchun faqat "-" belgisini ishlating
- Professional va aniq yozing
- O'zbek tilida

Faqat yuqoridagi formatda resume matnini yozing. Boshqa hech narsa kerak emas."""
    
    chat = LlmChat(
        api_key=api_key,
        session_id=f"resume_{resume_data.get('full_name', 'user')}",
        system_message="Siz professional resume yozuvchisiz. Faqat oddiy matn yozasiz, hech qanday formatting belgilari ishlatmaysiz."
    )
    
    chat.with_model("openai", "gpt-5.2")
    
    user_message = UserMessage(text=prompt)
    response = await chat.send_message(user_message)
    
    # Clean up the response - remove any markdown or formatting
    cleaned_response = response
    # Remove markdown bold
    cleaned_response = cleaned_response.replace('**', '')
    cleaned_response = cleaned_response.replace('__', '')
    # Remove markdown headers
    cleaned_response = cleaned_response.replace('###', '')
    cleaned_response = cleaned_response.replace('##', '')
    cleaned_response = cleaned_response.replace('#', '')
    # Remove extra asterisks
    cleaned_response = cleaned_response.replace('*', '')
    # Remove extra spaces
    cleaned_response = '\n'.join(line.strip() for line in cleaned_response.split('\n'))
    
    return cleaned_response