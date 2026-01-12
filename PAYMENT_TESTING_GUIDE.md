# To'lov Jarayonini Test Qilish

## Bot'ni Ishga Tushirish

**Terminal'da:**
```bash
cd /app/backend && \
BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" \
ADMIN_TELEGRAM_ID="173164531" \
PAYMENT_CARD="5614681900051172" \
RESUME_PRICE="15000" \
BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" \
python telegram_bot.py
```

## Test Jarayoni

### 1. Resume Yaratish

Telegram'da botga:
1. `/start` yuboring
2. `/resume` yuboring
3. Ma'lumotlarni kiriting:
   - Ism: Test User
   - Telefon: +998901234567
   - Email: test@example.com
   - Kasbi: Dasturchi
   - Ko'nikmalar: Python, JavaScript
   - Ish tajribasi: 2020-2023: Test kompaniya
   - Ta'lim: 2016-2020: TATU
   - Tillar: O'zbek, Ingliz
   - Qo'shimcha: /skip

4. "✅ Ha, resume yaratish" tugmasini bosing

**Natija:**
- ⏳ Progress xabarlari ko'rinadi
- 📄 Watermark bilan PDF olasiz

### 2. To'lov Cheki Yuborish

1. "💳 Watermarkni olib tashlash" tugmasini bosing

**Natija:**
```
💳 To'lov ma'lumotlari:

Karta raqami: 5614681900051172
Summa: 15000 so'm

To'lovni amalga oshiring va chek rasmini yuboring.
```

2. **Test uchun har qanday rasm yuboring** (chek o'rniga)

**Kutilgan natija:**
```
✅ To'lov cheki qabul qilindi!

⏳ Iltimos, admin to'lovingizni tasdiqlaguncha kutib turing.

To'lov tasdiqlangandan so'ng sizga watermarksiz resume PDF avtomatik yuboriladi.

⏱ Odatda bu jarayon bir necha daqiqa davom etadi.
```

### 3. Admin Tasdiqlash

**Admin (Telegram ID: 173164531) qabul qiladi:**
```
🔔 Yangi to'lov:

Foydalanuvchi: Test User (@username)
Telegram ID: 123456789
Summa: 15000 so'm
Resume ID: abc-123
To'lov ID: payment-456

[Chek rasmi]

[✅ Tasdiqlash] [❌ Rad etish]
```

**Admin "✅ Tasdiqlash" tugmasini bosadi**

### 4. Hodim Clean PDF Oladi

**Kutilgan natija (hodimga avtomatik):**
```
✅ To'lovingiz tasdiqlandi!

Watermarksiz professional resume tayyor. E'tiboringiz uchun rahmat!

[PDF fayl - resume_professional.pdf]
```

**Admin xabari yangilanadi:**
```
[Avvalgi xabar]

✅ TASDIQLANGAN - Clean PDF yuborildi
```

## Muammolar va Yechimlar

### Muammo 1: "Kutib turing" xabari kelmayapti

**Tekshirish:**
```bash
# Bot loglarini ko'ring
tail -f /var/log/telegram_bot.log
```

**Yechim:**
- Bot ishlab turganligini tekshiring
- Backend API ishlashini tekshiring

### Muammo 2: Clean PDF yuborilmayapti

**Tekshirish:**
```bash
# Bot loglarida quyidagilar bo'lishi kerak:
Admin action: approve for payment payment-456
Approving payment payment-456
Approve response status: 200
Found payment: {...}
Downloading clean PDF for resume abc-123
PDF response status: 200
PDF size: 12345 bytes
Sending PDF to user 123456789
PDF sent successfully
```

**Agar xatolik bo'lsa:**

1. **Backend API tekshirish:**
```bash
API_URL="https://jobprepuz.preview.emergentagent.com"

# Payment approve
curl -X PUT "$API_URL/api/payments/PAYMENT_ID/approve"

# Get payments
curl -X GET "$API_URL/api/payments"

# Get PDF
curl -X GET "$API_URL/api/resumes/RESUME_ID/pdf?watermark=false" -o test.pdf
```

2. **Bot ishlashini tekshirish:**
```bash
ps aux | grep telegram_bot.py
```

3. **Backend serverni tekshirish:**
```bash
curl -s http://localhost:8001/api/
```

### Muammo 3: Admin xabar olmayapti

**Sabab:** ADMIN_TELEGRAM_ID noto'g'ri

**Yechim:**
1. @userinfobot'dan to'g'ri ID oling
2. Bot'ni to'g'ri ID bilan qayta ishga tushiring

## To'liq Test Senariosi

**Muvaffaqiyatli test:**

1. ✅ Hodim `/resume` yuboring → PDF oladi (watermark bilan)
2. ✅ Hodim to'lov cheki yuboradi → "Kutib turing" xabari
3. ✅ Admin Telegram'da xabar oladi → Chek rasmi + tugmalar
4. ✅ Admin "Tasdiqlash" bosadi → Hodimga PDF yuboriladi
5. ✅ Hodim clean PDF oladi → Watermarksiz
6. ✅ Admin xabari yangilanadi → "TASDIQLANGAN"

**Agar biror qadam ishlamasa:**
- Bot loglarini tekshiring
- Backend loglarini tekshiring
- API endpoint'larni test qiling

## Debug Mode

Agar muammo davom etsa, bot'ni debug mode'da ishga tushiring:

```bash
cd /app/backend && \
BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" \
ADMIN_TELEGRAM_ID="173164531" \
PAYMENT_CARD="5614681900051172" \
RESUME_PRICE="15000" \
BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" \
python -u telegram_bot.py 2>&1 | tee /var/log/telegram_bot_debug.log
```

Barcha loglar `/var/log/telegram_bot_debug.log` faylida saqlanadi.

---

**Test muvaffaqiyatli o'tsa:**
- ✅ "Kutib turing" xabari ishlayapti
- ✅ Admin tasdiqlash ishlayapti
- ✅ Clean PDF avtomatik yuboriladi
- ✅ Barcha notification'lar ishlayapti

**Muammo bo'lsa, yuqoridagi debug usullarini ishlating va loglarni tekshiring!**
