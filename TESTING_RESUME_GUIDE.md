# Resume Yaratish - Test Qo'llanmasi

## Bot'ni ishga tushirish

**Terminal 1'da:**
```bash
cd /app/backend && \
BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" \
ADMIN_TELEGRAM_ID="173164531" \
PAYMENT_CARD="5614681900051172" \
RESUME_PRICE="15000" \
BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" \
python telegram_bot.py
```

## Test jarayoni

### 1. Telegram'da botni toping
- Botning username'ini @BotFather'dan oling
- Yoki Telegram'da qidiring

### 2. /start buyrug'ini yuboring
Javob:
```
Assalomu alaykum, [Ismingiz]! 👋

Men sizga professional resume yaratishda yordam beraman. 📄

AI yordamida zamonaviy va professional resume yaratamiz.

Rezyume tayyorlash uchun /resume buyrug'ini yuboring.
```

### 3. /resume buyrug'ini yuboring
Bot quyidagi ma'lumotlarni so'raydi:

**3.1. To'liq ism:**
```
Aliyev Vali Karimovich
```

**3.2. Telefon raqam:**
```
+998 90 123 45 67
```

**3.3. Email:**
```
vali@example.com
```

**3.4. Kasbi:**
```
Python Dasturchi
```

**3.5. Ko'nikmalar:**
```
- Python, Django, FastAPI
- PostgreSQL, MongoDB
- Docker, Git, CI/CD
- REST API dizayni
- Agile metodologiya
```

**3.6. Ish tajribasi:**
```
2020-2023: ABC Company - Senior Backend Developer
- 15 ta microservice yaratdim va deploy qildim
- API performance'ni 40% yaxshiladim
- Junior dasturchilarni o'qitdim

2018-2020: XYZ Startup - Junior Developer
- Backend API'lar yaratdim
- Database optimizatsiya qildim
```

**3.7. Ta'lim:**
```
2014-2018: TATU - Kompyuter injiniring
- GPA: 3.8/4.0
- Diplom loyihasi: E-commerce platforma
```

**3.8. Tillar:**
```
- O'zbek tili (Ona tili)
- Ingliz tili (B2 - Professional)
- Rus tili (C1 - Advanced)
```

**3.9. Qo'shimcha (ixtiyoriy):**
```
- AWS Certified Developer
- GitHub contributions: 500+ stars
- Hackathon 1-o'rin (2022)
```

Yoki `/skip` yuboring.

### 4. Tasdiqlash
Bot sizning barcha ma'lumotlaringizni ko'rsatadi:
```
📋 Resume ma'lumotlari:

👤 Ism: Aliyev Vali Karimovich
📞 Telefon: +998 90 123 45 67
📧 Email: vali@example.com
💼 Kasbi: Python Dasturchi

✅ Barcha ma'lumotlar to'g'rimi?
```

**Tugmalar:**
- ✅ Ha, resume yaratish
- ❌ Bekor qilish

### 5. Resume yaratish (MUHIM QADAM!)

"✅ Ha, resume yaratish" tugmasini bosganingizdan keyin:

**Birinchi xabar:**
```
⏳ Resume yaratish boshlandi...

🤖 AI yordamida professional resume tayyorlanmoqda
📄 PDF fayl generatsiya qilinmoqda

Iltimos, bir necha soniya kutib turing...
```

**Ikkinchi xabar (AI tugagach):**
```
✅ AI resume yozish tugadi!

📄 PDF yaratilmoqda...

Iltimos, yana bir oz kutib turing...
```

**PDF yuboriladi:**
```
✅ Resume tayyor!

⚠️ Resume watermark bilan tayyorlandi.
```

**PDF xususiyatlari:**
- 📱 Zamonaviy Canva-style dizayn
- 🎨 Ko'k gradient header
- 💼 Emoji ikonkalar
- 📊 Professional layout
- 🔤 Bullet points

### 6. Watermarkni olib tashlash

**Tugma:**
```
💳 Watermarkni olib tashlash
```

**Xabar:**
```
💳 To'lov ma'lumotlari:

Karta raqami: 5614681900051172
Summa: 15000 so'm

To'lovni amalga oshiring va chek rasmini yuboring.
```

### 7. Chek yuborish

To'lov cheki rasmini yuboring.

**Javob:**
```
✅ To'lov cheki qabul qilindi!

⏳ Iltimos, admin to'lovingizni tasdiqlaguncha kutib turing.

To'lov tasdiqlangandan so'ng sizga watermarksiz resume PDF avtomatik yuboriladi.

⏱ Odatda bu jarayon bir necha daqiqa davom etadi.
```

### 8. Admin tomonidan tasdiqlash

**Admin (siz) Telegram'da olasiz:**
```
🔔 Yangi to'lov:

Foydalanuvchi: Vali (@vali_uz)
Telegram ID: 987654321
Summa: 15000 so'm
Resume ID: abc-123-def
To'lov ID: payment-456-xyz

[Chek rasmi]

[✅ Tasdiqlash] [❌ Rad etish]
```

**✅ Tasdiqlash tugmasini bosing:**

**Hodimga avtomatik yuboriladi:**
```
✅ To'lovingiz tasdiqlandi! Watermarksiz resume tayyor.

[Clean PDF fayl]
```

## Xatolarni tekshirish

**Agar xatolik bo'lsa:**

1. Backend loglarni tekshiring:
```bash
tail -f /var/log/supervisor/backend.err.log
```

2. Bot loglarni tekshiring:
```bash
# Bot ishga tushirilgan terminalda ko'ring
```

3. API test qiling:
```bash
API_URL="https://jobprepuz.preview.emergentagent.com"
TOKEN=$(curl -s -X POST "$API_URL/api/auth/login" -H "Content-Type: application/json" -d '{"username":"admin","password":"admin123"}' | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

# Test resume creation
curl -X GET "$API_URL/api/resumes" -H "Authorization: Bearer $TOKEN"
```

## Agar resume yaratilmasa

**Muammo 1: AI xatolik**
- EMERGENT_LLM_KEY tekshiring
- Backend .env faylida mavjudligini tasdiqlang

**Muammo 2: PDF xatolik**
- reportlab, pillow, PyPDF2 o'rnatilganligini tekshiring
```bash
pip list | grep -E "(reportlab|pillow|PyPDF2)"
```

**Muammo 3: Timeout**
- AI javob berish uchun 10-30 soniya olishi mumkin
- Bu normal, kutish xabarlari ko'rsatiladi

## Muvaffaqiyatli natija

Agar hammasi to'g'ri ishlasa:
1. ✅ Resume 10-30 soniyada yaratiladi
2. ✅ Kutish xabarlari ko'rsatiladi
3. ✅ Watermark bilan PDF yuboriladi
4. ✅ To'lov jarayoni ishlaydi
5. ✅ Admin tasdiqlashi avtomatik
6. ✅ Clean PDF yuboriladi

---

**Savollar?** Loglarni tekshiring va muammoni toping!
