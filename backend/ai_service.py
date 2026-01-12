from emergentintegrations.llm.chat import LlmChat, UserMessage
import os
from dotenv import load_dotenv

load_dotenv()

async def generate_resume_content(resume_data: dict) -> str:
    """Generate professional, enhanced resume content using AI in Uzbek"""
    
    api_key = os.getenv('EMERGENT_LLM_KEY')
    if not api_key:
        raise ValueError("API key topilmadi")
    
    # Prepare additional info text
    additional_info = resume_data.get('additional', '')
    additional_section = f"• QO'SHIMCHA MA'LUMOT:\n{additional_info}" if additional_info else ""
    
    # Create advanced prompt for professional resume generation
    prompt = f"""
Siz 10 yillik tajribaga ega professional HR mutaxassis va resume yozuvchisiz. Sizning vazifangiz - berilgan ma'lumotlar asosida kompaniyalar uchun juda ta'sirchan va professional resume yaratish.

MUHIM: Resume hodimning imkoniyatlarini, yutuqlarini va kompaniyaga qanday qiymat qo'sha olishini ko'rsatishi kerak!

Hozirgi ma'lumotlar:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• ISM: {resume_data.get('full_name', '')}
• TELEFON: {resume_data.get('phone', '')}
• EMAIL: {resume_data.get('email', '')}
• KASB/LAVOZIM: {resume_data.get('profession', '')}

• KO'NIKMALAR:
{resume_data.get('skills', '')}

• ISH TAJRIBASI:
{resume_data.get('experience', '')}

• TA'LIM:
{resume_data.get('education', '')}

• TILLAR:
{resume_data.get('languages', '')}

{additional_section}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

VAZIFA: Yuqoridagi ma'lumotlarni professional resume formatida QAYTA YOZING.

QOIDALAR:

1. PROFESSIONAL SUMMARY yarating:
   - 3-4 jumla bilan hodimning asosiy kuchli tomonlarini ta'riflang
   - Kompaniyaga qanday foyda keltirishini ko'rsating
   - Motivatsiya va professional maqsadlarni aks ettiring

2. KO'NIKMALARNNI KENGAYTIRING:
   - Har bir ko'nikmani qisqacha tavsiflab bering
   - Malaka darajasini ko'rsating (Malakali, Tajribali, Mutaxassis)
   - Technical va soft skills'ni ajrating
   - 5-8 ta eng muhim ko'nikmani ta'kidlang

3. ISH TAJRIBASINI BOYITING:
   - Har bir lavozim uchun 3-4 ta konkret yutuqni yozing
   - Raqamlar va natijalar bilan tasvirlang (masalan: "20% samaradorlik oshirdi")
   - Action verbs ishlatilng (Boshqargan, Rivojlantirgan, Optimallashtirgan)
   - Mas'uliyat va loyihalarni batafsil ko'rsating

4. TA'LIMNI PROFESSIONAL KO'RINISHDA:
   - Diplom/sertifikat nomi
   - Muassasa nomi va joylashuvi
   - Bitirgan yili
   - Muhim saboqlar yoki loyihalar (agar bo'lsa)

5. TILLARNI DARAJASI BILAN:
   - Har bir til uchun daraja ko'rsating (Ona tili, Professional, O'rta, Boshlang'ich)
   - Sertifikatlar borligini eslatib o'ting

6. QO'SHIMCHA QIYMATLAR:
   - Sertifikatlar, mukofotlar, publikatsiyalar
   - Volunteer tajribasi
   - Professional jamiyatlarga a'zolik
   - Qo'shimcha proyektlar

FORMAT:
- O'zbek tilida yozing
- Har bir bo'lim ajratilgan bo'lsin
- Aniq, qisqa va ta'sirchan jumlalar
- ATS-friendly (keywords bilan)
- 1-2 sahifaga sig'adigan hajmda

MAQSAD: Kompaniya bu resumeni ko'rganida "Bu hodim bizga juda mos!" deb o'ylashi kerak!

Faqat tayyor resume matnini qaytaring, boshqa izohlar yoki tushuntirishlar kerak emas.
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