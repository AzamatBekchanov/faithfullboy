# Telegram Bot Qo'llanma

## Bot yaratish va sozlash

### 1. Bot yaratish (@BotFather)

1. Telegramda **@BotFather**'ni qidiring
2. `/start` buyrug'ini yuboring
3. `/newbot` buyrug'ini yuboring
4. Bot nomini kiriting (masalan: `Resume Builder Bot`)
5. Bot username'ini kiriting (masalan: `resume_builder_uz_bot`)
   - Username `bot` bilan tugashi kerak
   - Faqat lotin harflari, raqamlar va pastki chiziq
6. Bot yaratildi! Token saqlang:
   ```
   123456789:ABCdefGHIjklMNOpqrsTUVwxyz123456789
   ```

### 2. Admin Telegram ID olish

**Variant 1: @userinfobot**
1. Telegramda **@userinfobot**'ni qidiring
2. `/start` buyrug'ini yuboring
3. Sizning ID'ingiz ko'rsatiladi (masalan: `987654321`)

**Variant 2: @getmyid_bot**
1. **@getmyid_bot**'ga boring
2. Har qanday xabar yuboring
3. ID olasiz

### 3. To'lov karta raqamini tayyorlash

Foydalanuvchilarga ko'rsatiladigan format:
```
8600 1234 5678 9012
```

Yoki:
```
9860 **** **** 1234
```

## Admin panelda sozlash

### 1. Sozlamalar sahifasi

1. Admin panelga kiring: `http://localhost:3000/login`
   - Username: `admin`
   - Password: `admin123`

2. **Sozlamalar** sahifasiga o'ting (`/settings`)

3. Quyidagi maydonlarni to'ldiring:

#### Bot Token
```
123456789:ABCdefGHIjklMNOpqrsTUVwxyz123456789
```
*@BotFather'dan olgan token*

#### Admin Telegram ID
```
987654321
```
*Sizning Telegram ID*

#### To'lov karta raqami
```
8600 1234 5678 9012
```
*Foydalanuvchilar bu kartaga to'lov qiladi*

#### Resume narxi
```
15000
```
*So'mda (watermark olib tashlash narxi)*

#### AI API Key (ixtiyoriy)
```
sk-...
```
*O'z OpenAI API kalitingiz (bo'sh qoldirsangiz Emergent LLM key ishlatiladi)*

4. **Saqlash** tugmasini bosing

## Bot'ni ishga tushirish

### Variant 1: Environment o'zgaruvchilar bilan

```bash
cd /app/backend

BOT_TOKEN="123456789:ABCdefGHIjklMNOpqrsTUVwxyz123456789" \
ADMIN_TELEGRAM_ID="987654321" \
PAYMENT_CARD="8600 1234 5678 9012" \
RESUME_PRICE="15000" \
python telegram_bot.py
```

### Variant 2: Database'dan avtomatik yuklash

```bash
cd /app/backend
python telegram_bot.py
```

Bot admin panelda sozlangan ma'lumotlarni o'zi yuklab oladi.

### Production uchun (systemd service)

`/etc/systemd/system/resume-bot.service`:
```ini
[Unit]
Description=Resume Builder Telegram Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/app/backend
Environment="BOT_TOKEN=123456789:ABC..."
Environment="ADMIN_TELEGRAM_ID=987654321"
Environment="PAYMENT_CARD=8600 1234 5678 9012"
Environment="RESUME_PRICE=15000"
ExecStart=/usr/bin/python3 telegram_bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Ishga tushirish:
```bash
sudo systemctl daemon-reload
sudo systemctl enable resume-bot
sudo systemctl start resume-bot
sudo systemctl status resume-bot
```

## Foydalanuvchi uchun qo'llanma

### Bot buyruqlari

- `/start` - Botni boshlash
- `/resume` - Resume yaratishni boshlash
- `/skip` - Qo'shimcha ma'lumotni o'tkazib yuborish

### Resume yaratish jarayoni

1. **Boshlash**
   ```
   /resume
   ```

2. **Ma'lumotlarni kiritish** (ketma-ket):
   - ✅ To'liq ism: `Aliyev Vali Karimovich`
   - ✅ Telefon: `+998 90 123 45 67`
   - ✅ Email: `vali@example.com`
   - ✅ Kasbi: `Python Dasturchi`
   - ✅ Ko'nikmalar:
     ```
     - Python, Django, FastAPI
     - PostgreSQL, MongoDB
     - Docker, Git
     ```
   - ✅ Ish tajribasi:
     ```
     2020-2023: ABC Company - Backend Developer
     2018-2020: XYZ Startup - Junior Developer
     ```
   - ✅ Ta'lim:
     ```
     2014-2018: TATU - Kompyuter injiniring
     ```
   - ✅ Tillar:
     ```
     - O'zbek tili (Ona tili)
     - Ingliz tili (B2)
     - Rus tili (C1)
     ```
   - ⚠️ Qo'shimcha (ixtiyoriy): `/skip` yoki ma'lumot kiriting

3. **Tasdiqlash**
   - Bot barcha ma'lumotlarni ko'rsatadi
   - "✅ Ha, resume yaratish" tugmasini bosing

4. **Resume olish**
   - Bot watermark bilan PDF yuboradi
   - "💳 Watermarkni olib tashlash" tugmasini bosing

5. **To'lov**
   - Karta raqami va summa ko'rsatiladi
   - To'lovni amalga oshiring
   - Chek rasmini yuboring

6. **Tasdiqlash**
   - Admin to'lovni ko'radi
   - Tasdiqlasa, toza PDF keladi

## Admin uchun to'lovlarni boshqarish

### 1. Telegram'da xabar olish

Foydalanuvchi to'lov cheki yuborsa, admin Telegram'da xabar oladi:

```
🔔 Yangi to'lov:

Foydalanuvchi: Vali (@vali_uz)
Telegram ID: 987654321
Summa: 15,000 so'm
Resume ID: abc-123-def
To'lov ID: payment-456-xyz

[Chek rasmi]

[✅ Tasdiqlash] [❌ Rad etish]
```

### 2. Tasdiqlash

**✅ Tasdiqlash tugmasi**:
- To'lov "Tasdiqlangan" holatiga o'tadi
- Foydalanuvchiga toza PDF yuboriladi
- Admin panelda statistika yangilanadi

**❌ Rad etish tugmasi**:
- To'lov "Rad etilgan" holatiga o'tadi
- Foydalanuvchiga xabar yo'q
- Admin panelda ko'rinadi

### 3. Admin panelda boshqarish

**To'lovlar sahifasi** (`/payments`):
- Barcha to'lovlarni ko'rish
- Chek rasmlarini ochish
- Status bo'yicha filtrlash
- Tasdiqlash/Rad etish

## Muammolarni hal qilish

### Bot javob bermayapti

**Tekshirish**:
```bash
# Bot ishlab turganini tekshiring
ps aux | grep telegram_bot.py

# Loglarni ko'ring
python telegram_bot.py
```

**Yechim**:
1. Bot Token to'g'riligini tekshiring
2. Backend serveri ishlab turganligini tasdiqlang
3. Internet aloqasini tekshiring

### Admin xabar olmayapti

**Tekshirish**:
1. Admin Telegram ID to'g'rimi?
2. Admin bot'ni `/start` qilganmi?
3. Bot admin'ga xabar yuborish huquqiga egami?

**Yechim**:
1. Admin panelda Telegram ID'ni qayta tekshiring
2. Bot'ga `/start` buyrug'ini yuboring
3. Bot'ni qaytadan ishga tushiring

### PDF yaratilmayapti

**Tekshirish**:
```bash
# ReportLab o'rnatilganini tekshiring
pip list | grep reportlab

# AI API key tekshirish
echo $EMERGENT_LLM_KEY
```

**Yechim**:
1. `pip install reportlab pillow PyPDF2`
2. AI API key to'g'riligini tekshiring
3. Backend loglarni ko'ring

### To'lov cheki yuklanmayapti

**Sabab**: Rasm hajmi juda katta

**Yechim**:
1. Rasmni kichikroq hajmda yuborish
2. Siqilgan formatda (JPEG)

## Qo'shimcha imkoniyatlar

### Webhook o'rnatish (Polling o'rniga)

**Afzalliklari**:
- Tezroq javob
- Server resurslari kamroq
- Production uchun tavsiya etiladi

**O'rnatish**:
```python
from telegram.ext import Application

application = Application.builder().token(token).build()

# Webhook URL
webhook_url = "https://yourdomain.com/webhook"

application.run_webhook(
    listen="0.0.0.0",
    port=8443,
    url_path="webhook",
    webhook_url=webhook_url
)
```

### Statistika

Admin panelda:
- Jami bot foydalanuvchilari
- Kunlik yangi foydalanuvchilar
- Resume conversion rate
- To'lov conversion rate

### Xabarlarni sozlash

Bot xabarlarini o'zgartirish uchun `/app/backend/telegram_bot.py` faylini tahrirlang:

```python
# Xush kelibsiz xabari
welcome_text = """Assalomu alaykum! 👋

Men sizga professional resume yaratishda yordam beraman.
"""

# To'lov xabari
payment_text = f"""💳 To'lov ma'lumotlari:

Karta: {self.payment_card}
Summa: {self.resume_price} so'm
"""
```

## Xavfsizlik

1. **Bot Token**'ni hech qachon GitHub'ga yuklamang
2. **Admin Telegram ID**'ni tasdiqlang
3. **To'lov cheklari**ni xavfsiz saqlang
4. **Spam himoyasi**: Rate limiting qo'shing
5. **Backup**: Ma'lumotlar bazasini muntazam saqlang

## Monitoring

### Loglar
```bash
# Real-time loglar
tail -f /var/log/resume-bot.log

# Xatolarni qidirish
grep ERROR /var/log/resume-bot.log
```

### Statusni tekshirish
```bash
# Service status
sudo systemctl status resume-bot

# Bot process
ps aux | grep telegram_bot
```

---

**Yordam kerakmi?** 
Savollar uchun: support@resumebuilder.uz