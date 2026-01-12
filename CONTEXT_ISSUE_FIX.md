# MUAMMO: Bot to'lov chekini qabul qilmayapti

## Sababi

Bot'da context yo'qolgan bo'lishi mumkin. Bu quyidagi holatlarda yuz beradi:
1. Bot qayta ishga tushirilgan
2. Session timeout
3. Telegram server tarafdan context tozalangan

## Yechim

### 1. Bot'ni to'g'ri ketma-ketlikda test qiling

**MUHIM: Barcha qadamlarni ketma-ket, bir session'da bajaring!**

```
STEP 1: Bot'ni ishga tushiring
STEP 2: Telegram'da /start
STEP 3: /resume
STEP 4: Ma'lumotlarni kiriting
STEP 5: PDF olasiz
STEP 6: DARHOL "Watermarkni olib tashlash" tugmasini bosing
STEP 7: DARHOL chek rasmini yuboring
```

**Agar siz qadamlar orasida kutib turgan bo'lsangiz yoki bot'ni restart qilgan bo'lsangiz, context yo'qoladi!**

### 2. Bot'ni restart qiling va qayta test qiling

**Terminal'da:**
```bash
# Avval eski bot'ni to'xtating
pkill -f telegram_bot.py

# Yangi bot'ni ishga tushiring
cd /app/backend && \
BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" \
ADMIN_TELEGRAM_ID="173164531" \
PAYMENT_CARD="5614681900051172" \
RESUME_PRICE="15000" \
BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" \
python -u telegram_bot.py 2>&1 | tee /var/log/bot_test.log
```

### 3. To'liq test (bir sessionda!)

**1. /start yuboring**

**2. /resume yuboring va barcha ma'lumotlarni kiriting:**
```
Ism: Test Hodim
Telefon: +998901234567
Email: test@test.com
Kasbi: Dasturchi
Ko'nikmalar:
- Python
- JavaScript
- SQL

Ish tajribasi:
2020-2023: ABC Company - Developer

Ta'lim:
2016-2020: TATU

Tillar:
- O'zbek tili
- Ingliz tili

Qo'shimcha: /skip
```

**3. "✅ Ha, resume yaratish" tugmasini bosing**

Natija:
```
⏳ Resume yaratish boshlandi...
🤖 AI professional resume tayyorlanmoqda...
✅ AI tugadi! PDF yaratilmoqda...
✅ Resume tayyor!
[PDF yuboriladi]

Watermarkni olib tashlash uchun 15000 so'm to'lov qiling.
[💳 Watermarkni olib tashlash] tugmasi
```

**4. DARHOL "💳 Watermarkni olib tashlash" tugmasini bosing**

Natija:
```
💳 To'lov ma'lumotlari:

Karta raqami: 5614681900051172
Summa: 15000 so'm

To'lovni amalga oshiring va chek rasmini yuboring.
```

**5. DARHOL har qanday rasm yuboring (chek o'rniga test uchun)**

Kutilgan natija:
```
✅ To'lov cheki qabul qilindi!

⏳ Iltimos, admin to'lovingizni tasdiqlaguncha kutib turing.

To'lov tasdiqlangandan so'ng sizga watermarksiz resume PDF avtomatik yuboriladi.

⏱ Odatda bu jarayon bir necha daqiqa davom etadi.
```

### 4. Loglarni tekshiring

**Bot loglarida ko'rinishi kerak:**
```
Received photo from user 123456789
Context user_data: {'payment_resume_id': 'abc-123', ...}
Processing receipt for resume abc-123
Sending payment request to API for user 123456789
Payment API response status: 200
Payment created: payment-456
Sending notification to admin 173164531
Admin notification sent
Confirmation sent to user
```

**Agar context bo'sh bo'lsa:**
```
Received photo from user 123456789
Context user_data: {}
payment_resume_id not found in context for user 123456789
```

Bu holda hodim quyidagi xabarni oladi:
```
❌ Xatolik: To'lov ma'lumotlari topilmadi.

Iltimos, avval resume yaratib, 'Watermarkni olib tashlash' tugmasini bosing, 
keyin chek rasmini yuboring.
```

### 5. Agar context yo'qolgan bo'lsa

**Yechim:** Barcha jarayonni qaytadan boshlang (1-5 qadamlar), lekin bu safar **tezroq** va **uzilishsiz** bajaring:

1. /resume
2. Ma'lumotlarni kiriting
3. PDF oling
4. **DARHOL** "Watermarkni olib tashlash" bosing
5. **DARHOL** rasm yuboring

**Muhim:** Qadamlar orasida 30 soniyadan ko'p kutmang!

### 6. Debug mode

Agar muammo davom etsa:

```bash
cd /app/backend

# Debug mode bilan ishga tushiring
BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" \
ADMIN_TELEGRAM_ID="173164531" \
PAYMENT_CARD="5614681900051172" \
RESUME_PRICE="15000" \
BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" \
python -u telegram_bot.py

# Loglar real-time'da ko'rinadi
```

### 7. Backend API tekshirish

Agar bot ishlayotgan bo'lsa lekin javob bermasa:

```bash
# Backend ishlashini tekshiring
curl http://localhost:8001/api/

# Payment endpoint
curl -X POST "https://jobprepuz.preview.emergentagent.com/api/payments" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "123456789",
    "resume_id": "test-resume-id",
    "amount": 15000,
    "receipt_image": "data:image/jpeg;base64,test"
  }'
```

## Xulosa

**Muammo:** Context yo'qolishi
**Yechim:** Barcha qadamlarni bir sessionda, tezda bajaring
**Debug:** Bot loglarini real-time ko'ring

**Agar hali ham ishlamasa:**
1. Bot'ni restart qiling
2. Backend'ni restart qiling: `sudo supervisorctl restart backend`
3. Barcha jarayonni qaytadan boshlang

---

**Test muvaffaqiyatli bo'lishi uchun:**
✅ Bot ishlab turishi kerak
✅ Backend ishlashi kerak  
✅ Barcha qadamlar bir sessionda
✅ Tez harakat qiling (context yo'qolmasligi uchun)
