# Resume Builder SaaS Platform

Telegram bot orqali professional resume yaratish uchun to'liq SaaS platforma.

## 📋 Loyiha haqida

Bu loyiha ish izlovchilarga AI yordamida professional rezyume yaratishda yordam beruvchi Telegram bot va admin panelidan iborat.

### Biznes modeli:
- Resume watermark bilan yaratiladi (PDF)
- Watermarkni olib tashlash uchun to'lov (15,000 so'm)
- Admin to'lovni tasdiqlaydi va toza PDF yuboradi

## 🚀 Texnologiyalar

### Backend:
- **FastAPI** - REST API
- **Python Telegram Bot** - Telegram bot
- **MongoDB** - Ma'lumotlar bazasi
- **Motor** - Async MongoDB driver
- **ReportLab** - PDF generatsiya
- **OpenAI GPT-5.2** - AI resume yozish
- **Emergent LLM Key** - Universal API key

### Frontend:
- **React 19** - UI framework
- **Tailwind CSS** - Styling
- **Shadcn/UI** - UI komponentlar
- **Recharts** - Grafiklar
- **Axios** - API so'rovlar
- **React Router** - Routing

## 📦 O'rnatish

### 1. Talablar
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd frontend
yarn install
```

### 2. Environment sozlamalari

#### Backend (.env)
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=resume_builder
CORS_ORIGINS=*
EMERGENT_LLM_KEY=sk-emergent-bCe3424515611C42aC
JWT_SECRET=your-secret-key-change-in-production
```

#### Frontend (.env)
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

### 3. Admin user yaratish
```bash
cd backend
python create_admin.py
```

**Default login ma'lumotlari:**
- Username: `admin`
- Password: `admin123`

### 4. Serverni ishga tushirish

```bash
# Backend
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --reload

# Frontend
cd frontend
yarn start
```

## 🤖 Telegram Bot sozlash

### 1. Bot yaratish
1. Telegram'da @BotFather'ga boring
2. `/newbot` buyrug'ini yuboring
3. Bot nomini va username'ini kiriting
4. Bot token'ini saqlang

### 2. Admin Telegram ID olish
1. @userinfobot'ga boring
2. `/start` buyrug'ini yuboring
3. Sizning Telegram ID'ingizni ko'rsatadi

### 3. Admin panelda sozlash
1. Admin panelga kiring (http://localhost:3000)
2. **Sozlamalar** sahifasiga o'ting
3. Quyidagi ma'lumotlarni kiriting:
   - **Bot Token**: @BotFather'dan olgan token
   - **Admin Telegram ID**: Sizning Telegram ID
   - **To'lov karta raqami**: Masalan `8600 1234 5678 9012`
   - **Resume narxi**: `15000` (so'm)

### 4. Bot'ni ishga tushirish
```bash
cd backend
python telegram_bot.py
```

Yoki environment o'zgaruvchilar bilan:
```bash
BOT_TOKEN=your-bot-token \
ADMIN_TELEGRAM_ID=your-telegram-id \
PAYMENT_CARD="8600 1234 5678 9012" \
RESUME_PRICE=15000 \
python telegram_bot.py
```

## 📱 Foydalanish

### Telegram Bot

1. **Boshlash**: `/start` - Bot bilan tanishuv
2. **Resume yaratish**: `/resume` - Resume yaratish jarayonini boshlash
3. Bot quyidagi ma'lumotlarni so'raydi:
   - To'liq ism
   - Telefon raqam
   - Email
   - Kasbi
   - Ko'nikmalar
   - Ish tajribasi
   - Ta'lim
   - Tillar
   - Qo'shimcha ma'lumot (ixtiyoriy)

4. **Resume olish**: Bot watermark bilan PDF yuboradi
5. **To'lov**: "Watermarkni olib tashlash" tugmasini bosing
6. **Chek yuborish**: To'lov cheki rasmini yuboring
7. **Tasdiqlash**: Admin tasdiqlasa, toza PDF olasiz

### Admin Panel

Admin panel manzili: `http://localhost:3000`

#### Sahifalar:

1. **Boshqaruv paneli** (`/`)
   - Umumiy statistika
   - Jami foydalanuvchilar
   - Jami rezyumelar
   - Tasdiqlangan to'lovlar
   - Jami tushum
   - 7 kunlik grafik

2. **Foydalanuvchilar** (`/users`)
   - Barcha foydalanuvchilar ro'yxati
   - Qidiruv funksiyasi
   - Telegram ID va username

3. **To'lovlar** (`/payments`)
   - To'lov so'rovlari
   - Chek rasmlarini ko'rish
   - Tasdiqlash/Rad etish
   - Status filtrlash

4. **Rezyumelar** (`/resumes`)
   - Barcha rezyumelar
   - PDF yuklab olish (watermark bilan/siz)
   - Qidiruv funksiyasi

5. **Statistika** (`/analytics`)
   - Kunlik statistika grafiklari
   - Foydalanuvchilar dinamikasi
   - Rezyumelar dinamikasi
   - Tushum grafigi

6. **Sozlamalar** (`/settings`)
   - Bot Token
   - Admin Telegram ID
   - To'lov karta raqami
   - Resume narxi
   - AI API key

## 🔐 API Endpoints

### Authentication
- `POST /api/auth/register` - Admin ro'yxatdan o'tish
- `POST /api/auth/login` - Login

### Settings
- `GET /api/settings` - Sozlamalarni olish
- `PUT /api/settings` - Sozlamalarni yangilash

### Users
- `GET /api/users` - Foydalanuvchilar ro'yxati
- `POST /api/users` - Yangi foydalanuvchi

### Resumes
- `GET /api/resumes` - Rezyumelar ro'yxati
- `POST /api/resumes` - Yangi resume
- `GET /api/resumes/{id}/pdf` - PDF yuklab olish

### Payments
- `GET /api/payments` - To'lovlar ro'yxati
- `POST /api/payments` - Yangi to'lov
- `PUT /api/payments/{id}/approve` - To'lovni tasdiqlash
- `PUT /api/payments/{id}/reject` - To'lovni rad etish

### Analytics
- `GET /api/analytics/stats` - Umumiy statistika
- `GET /api/analytics/daily` - Kunlik statistika

## 🎨 Dizayn

### Ranglар:
- **Primary**: #0F172A (Deep Navy)
- **Accent**: #2563EB (Vibrant Blue)
- **Background**: #F8FAFC (Light Slate)
- **Success**: #10B981 (Green)
- **Warning**: #F59E0B (Orange)
- **Destructive**: #EF4444 (Red)

### Shriftlar:
- **Sarlavhalar**: Manrope (Bold/ExtraBold)
- **Matn**: Inter (Regular/Medium)

## 📊 Database Schema

### Collections:

1. **users**
   ```json
   {
     "id": "uuid",
     "telegram_id": 123456789,
     "username": "@username",
     "first_name": "Name",
     "created_at": "ISO datetime"
   }
   ```

2. **resumes**
   ```json
   {
     "id": "uuid",
     "user_id": "user_id",
     "data": {
       "full_name": "Name",
       "phone": "+998...",
       "email": "email@example.com",
       "profession": "Job title",
       "skills": "Skills list",
       "experience": "Work experience",
       "education": "Education",
       "languages": "Languages",
       "additional": "Additional info"
     },
     "watermarked": true,
     "pdf_url": null,
     "created_at": "ISO datetime"
   }
   ```

3. **payments**
   ```json
   {
     "id": "uuid",
     "user_id": "user_id",
     "resume_id": "resume_id",
     "amount": 15000,
     "receipt_image": "base64_string",
     "status": "pending|approved|rejected",
     "created_at": "ISO datetime",
     "processed_at": "ISO datetime"
   }
   ```

4. **settings**
   ```json
   {
     "id": "uuid",
     "bot_token": "token",
     "admin_telegram_id": "telegram_id",
     "payment_card": "8600 ...",
     "resume_price": 15000,
     "api_key": "sk-...",
     "updated_at": "ISO datetime"
   }
   ```

5. **admin_users**
   ```json
   {
     "id": "uuid",
     "username": "admin",
     "password_hash": "hashed_password",
     "created_at": "ISO datetime"
   }
   ```

## 🔧 Development

### Yangi admin qo'shish
```python
python create_admin.py
# Yoki kod orqali:
from auth import get_password_hash
import uuid
from datetime import datetime, timezone

admin_data = {
    "id": str(uuid.uuid4()),
    "username": "newadmin",
    "password_hash": get_password_hash("password"),
    "created_at": datetime.now(timezone.utc).isoformat()
}
await db.admin_users.insert_one(admin_data)
```

## 🐛 Troubleshooting

### Bot ishlamayapti
1. Bot Token to'g'ri kiritilganligini tekshiring
2. Admin Telegram ID to'g'ri ekanligini tasdiqlang
3. Backend serveri ishlab turganligini tekshiring
4. Loglarni ko'ring: `python telegram_bot.py`

### PDF yaratilmayapti
1. ReportLab o'rnatilganligini tekshiring
2. AI API key to'g'ri ekanligini tasdiqlang
3. Backend loglarni tekshiring

### Admin panel ochilmayapti
1. Frontend serveri ishlab turganligini tekshiring
2. Backend URL to'g'ri sozlanganligini tekshiring
3. Browser console'ni tekshiring

## 📝 Keyingi qadamlar

1. **Telegram Bot webhook**'ga o'tkazish (polling o'rniga)
2. **Email notifications** qo'shish
3. **Template tanlash** (turli resume shablonlar)
4. **Multi-language support** (rus, ingliz)
5. **Payment gateway integratsiyasi** (Click, Payme)
6. **Export qo'shimcha formatlar** (DOCX, TXT)
7. **Resume preview** admin panelda
8. **Bulk operations** (bir nechta resume yuklab olish)

## 📄 License

MIT License

## 🤝 Hissa qo'shish

Iltimos, pull request yuboring yoki issue yarating.

## 📧 Aloqa

Savollar uchun: support@resumebuilder.uz

---

**Muhim eslatma**: Production'da:
- `JWT_SECRET`'ni o'zgartiring
- `admin123` parolni o'zgartiring  
- HTTPS ishlatilsin
- Environment variables'ni xavfsiz saqlang
- Database backup sozlang
- Rate limiting qo'shing
- CORS sozlamalarini cheklang