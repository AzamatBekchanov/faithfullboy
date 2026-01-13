from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ConversationHandler, filters, ContextTypes
import os
import logging
from datetime import datetime, timezone
import aiohttp
import uuid
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Conversation states
(FULL_NAME, PHONE, EMAIL, PROFESSION, SKILLS, 
 EXPERIENCE, EDUCATION, LANGUAGES, ADDITIONAL, PHOTO, CONFIRM) = range(11)

# API URL - must be set in production
API_URL = os.environ.get('BACKEND_URL')
if not API_URL:
    # Fallback only for local development
    API_URL = 'http://localhost:8001/api'
    logger.warning("BACKEND_URL not set, using localhost (development only)")

class ResumeBot:
    def __init__(self):
        self.bot_token = None
        self.admin_id = None
        self.payment_card = None
        self.resume_price = 15000.0
        
    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start command handler"""
        user = update.effective_user
        
        # Register user in database
        async with aiohttp.ClientSession() as session:
            try:
                user_data = {
                    "telegram_id": user.id,
                    "username": user.username,
                    "first_name": user.first_name
                }
                async with session.post(f"{API_URL}/users", json=user_data) as resp:
                    if resp.status in [200, 201]:
                        logger.info(f"User {user.id} registered")
            except Exception as e:
                logger.error(f"Error registering user: {e}")
        
        welcome_text = f"""Assalomu alaykum, {user.first_name}! 👋

Men sizga professional resume yaratishda yordam beraman. 📄

AI yordamida zamonaviy va professional resume yaratamiz.

Rezyume tayyorlash uchun /resume buyrug'ini yuboring."""
        
        await update.message.reply_text(welcome_text)
    
    async def start_resume(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Start resume creation process"""
        await update.message.reply_text(
            "Ajoyib! Keling, resume ma'lumotlarini to'ldiramiz.\n\n"
            "Iltimos, to'liq ismingizni kiriting:"
        )
        return FULL_NAME
    
    async def get_full_name(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['full_name'] = update.message.text
        await update.message.reply_text("Telefon raqamingizni kiriting (masalan: +998 90 123 45 67):")
        return PHONE
    
    async def get_phone(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['phone'] = update.message.text
        await update.message.reply_text("Email manzilingizni kiriting:")
        return EMAIL
    
    async def get_email(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['email'] = update.message.text
        await update.message.reply_text("Kasbingizni kiriting (masalan: Dasturchi, Dizayner):")
        return PROFESSION
    
    async def get_profession(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['profession'] = update.message.text
        await update.message.reply_text(
            "Ko'nikmalaringizni kiriting (har birini yangi qatordan):\n"
            "Masalan:\n- Python\n- JavaScript\n- SQL"
        )
        return SKILLS
    
    async def get_skills(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['skills'] = update.message.text
        await update.message.reply_text(
            "Ish tajribangizni kiriting:\n"
            "Masalan:\n2020-2023: ABC kompaniyasi - Dasturchi"
        )
        return EXPERIENCE
    
    async def get_experience(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['experience'] = update.message.text
        await update.message.reply_text(
            "Ta'limingiz haqida ma'lumot kiriting:\n"
            "Masalan:\n2016-2020: TATU - Kompyuter injiniring"
        )
        return EDUCATION
    
    async def get_education(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['education'] = update.message.text
        await update.message.reply_text(
            "Bilgan tillaringizni kiriting:\n"
            "Masalan:\n- O'zbek tili (Ona tili)\n- Ingliz tili (B2)"
        )
        return LANGUAGES
    
    async def get_languages(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['languages'] = update.message.text
        await update.message.reply_text(
            "Qo'shimcha ma'lumot kiriting (sertifikatlar, mukofotlar va h.k.)\n"
            "Yoki /skip buyrug'ini yuboring:"
        )
        return ADDITIONAL
    
    async def get_additional(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.text != '/skip':
            context.user_data['additional'] = update.message.text
        else:
            context.user_data['additional'] = None
        
        # Ask for photo
        await update.message.reply_text(
            "📸 Professional rasmingizni yuboring.\n\n"
            "Bu rasm CV'ingizda ko'rinadi.\n\n"
            "Agar rasmingiz bo'lmasa, /skip buyrug'ini yuboring."
        )
        return PHOTO
    
    async def get_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.message.photo:
            # Get the largest photo
            photo = update.message.photo[-1]
            file = await context.bot.get_file(photo.file_id)
            file_bytes = await file.download_as_bytearray()
            
            # Save as base64
            import base64
            base64_image = base64.b64encode(bytes(file_bytes)).decode('utf-8')
            context.user_data['photo'] = f"data:image/jpeg;base64,{base64_image}"
            
            await update.message.reply_text("✅ Rasm qabul qilindi!")
        
        # Show summary
        summary = f"""📋 Resume ma'lumotlari:

👤 Ism: {context.user_data['full_name']}
📞 Telefon: {context.user_data['phone']}
📧 Email: {context.user_data['email']}
💼 Kasbi: {context.user_data['profession']}
📸 Rasm: {'Ha' if context.user_data.get('photo') else 'Yo\'q'}

✅ Barcha ma'lumotlar to'g'rimi?"""
        
        keyboard = [
            [InlineKeyboardButton("✅ Ha, resume yaratish", callback_data="create_resume")],
            [InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(summary, reply_markup=reply_markup)
        return CONFIRM
    
    async def skip_photo(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['photo'] = None
        
        summary = f"""📋 Resume ma'lumotlari:

👤 Ism: {context.user_data['full_name']}
📞 Telefon: {context.user_data['phone']}
📧 Email: {context.user_data['email']}
💼 Kasbi: {context.user_data['profession']}
📸 Rasm: Yo'q

✅ Barcha ma'lumotlar to'g'rimi?"""
        
        keyboard = [
            [InlineKeyboardButton("✅ Ha, resume yaratish", callback_data="create_resume")],
            [InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(summary, reply_markup=reply_markup)
        return CONFIRM
    
    async def skip_additional(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        context.user_data['additional'] = None
        
        summary = f"""📋 Resume ma'lumotlari:

👤 Ism: {context.user_data['full_name']}
📞 Telefon: {context.user_data['phone']}
📧 Email: {context.user_data['email']}
💼 Kasbi: {context.user_data['profession']}

✅ Barcha ma'lumotlar to'g'rimi?"""
        
        keyboard = [
            [InlineKeyboardButton("✅ Ha, resume yaratish", callback_data="create_resume")],
            [InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(summary, reply_markup=reply_markup)
        return CONFIRM
    
    async def create_resume(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        if query.data == "cancel":
            await query.edit_message_text("Resume yaratish bekor qilindi. /resume buyrug'i bilan qaytadan boshlang.")
            return ConversationHandler.END
        
        # Send processing message
        processing_msg = await query.edit_message_text(
            "⏳ Resume yaratish boshlandi...\n\n"
            "🤖 AI yordamida professional resume tayyorlanmoqda\n"
            "📄 PDF fayl generatsiya qilinmoqda\n\n"
            "Iltimos, bir necha soniya kutib turing..."
        )
        
        try:
            user = update.effective_user
            
            # Get user from database
            async with aiohttp.ClientSession() as session:
                # Create resume in database
                resume_data = {
                    "user_id": str(user.id),
                    "data": {
                        "full_name": context.user_data['full_name'],
                        "phone": context.user_data['phone'],
                        "email": context.user_data['email'],
                        "profession": context.user_data['profession'],
                        "skills": context.user_data['skills'],
                        "experience": context.user_data['experience'],
                        "education": context.user_data['education'],
                        "languages": context.user_data['languages'],
                        "additional": context.user_data.get('additional')
                    },
                    "watermarked": True
                }
                
                async with session.post(f"{API_URL}/resumes", json=resume_data) as resp:
                    if resp.status in [200, 201]:
                        resume = await resp.json()
                        resume_id = resume['id']
                        
                        # Update processing message
                        await processing_msg.edit_text(
                            "✅ AI resume yozish tugadi!\n\n"
                            "📄 PDF yaratilmoqda...\n\n"
                            "Iltimos, yana bir oz kutib turing..."
                        )
                        
                        # Download watermarked PDF
                        async with session.get(f"{API_URL}/resumes/{resume_id}/pdf?watermark=true") as pdf_resp:
                            if pdf_resp.status == 200:
                                pdf_bytes = await pdf_resp.read()
                                
                                # Delete processing message
                                await processing_msg.delete()
                                
                                # Send PDF to user
                                await context.bot.send_document(
                                    chat_id=user.id,
                                    document=pdf_bytes,
                                    filename=f"resume_{context.user_data['full_name']}.pdf",
                                    caption="✅ Resume tayyor!\n\n⚠️ Resume watermark bilan tayyorlandi."
                                )
                                
                                # Show payment button
                                keyboard = [
                                    [InlineKeyboardButton("💳 Watermarkni olib tashlash", callback_data=f"remove_watermark_{resume_id}")]
                                ]
                                reply_markup = InlineKeyboardMarkup(keyboard)
                                
                                await context.bot.send_message(
                                    chat_id=user.id,
                                    text=f"Watermarkni olib tashlash uchun {self.resume_price} so'm to'lov qiling.",
                                    reply_markup=reply_markup
                                )
                                
                                # Store resume_id
                                context.user_data['last_resume_id'] = resume_id
                            else:
                                await processing_msg.edit_text("❌ PDF yaratishda xatolik yuz berdi. Qaytadan urinib ko'ring.")
                    else:
                        await processing_msg.edit_text("❌ Resume yaratishda xatolik yuz berdi. Qaytadan urinib ko'ring.")
        
        except Exception as e:
            logger.error(f"Error creating resume: {e}")
            try:
                await processing_msg.edit_text("❌ Xatolik yuz berdi. Iltimos qaytadan urinib ko'ring.")
            except:
                await context.bot.send_message(
                    chat_id=user.id,
                    text="❌ Xatolik yuz berdi. Iltimos qaytadan urinib ko'ring."
                )
        
        return ConversationHandler.END
    
    async def handle_payment_request(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        resume_id = query.data.replace("remove_watermark_", "")
        context.user_data['payment_resume_id'] = resume_id
        
        payment_text = f"""💳 To'lov ma'lumotlari:

Karta raqami: {self.payment_card}
Summa: {self.resume_price} so'm

To'lovni amalga oshiring va chek rasmini yuboring."""
        
        await query.edit_message_text(payment_text)
    
    async def handle_receipt_image(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle receipt image upload"""
        user = update.effective_user
        logger.info(f"Received photo from user {user.id}")
        logger.info(f"Context user_data: {context.user_data}")
        
        if 'payment_resume_id' not in context.user_data:
            logger.warning(f"payment_resume_id not found in context for user {user.id}")
            await update.message.reply_text(
                "❌ Xatolik: To'lov ma'lumotlari topilmadi.\n\n"
                "Iltimos, avval resume yaratib, 'Watermarkni olib tashlash' tugmasini bosing, "
                "keyin chek rasmini yuboring."
            )
            return
        
        logger.info(f"Processing receipt for resume {context.user_data['payment_resume_id']}")
        
        photo = update.message.photo[-1]
        file = await context.bot.get_file(photo.file_id)
        file_bytes = await file.download_as_bytearray()
        
        # Create payment record
        import base64
        base64_image = base64.b64encode(bytes(file_bytes)).decode('utf-8')
        receipt_image = f"data:image/jpeg;base64,{base64_image}"
        
        logger.info(f"Sending payment request to API for user {user.id}")
        
        async with aiohttp.ClientSession() as session:
            payment_data = {
                "user_id": str(user.id),
                "resume_id": context.user_data['payment_resume_id'],
                "amount": self.resume_price,
                "receipt_image": receipt_image
            }
            
            async with session.post(f"{API_URL}/payments", json=payment_data) as resp:
                logger.info(f"Payment API response status: {resp.status}")
                if resp.status in [200, 201]:
                    payment = await resp.json()
                    logger.info(f"Payment created: {payment['id']}")
                    
                    # Send notification to admin
                    if self.admin_id:
                        keyboard = [
                            [InlineKeyboardButton("✅ Tasdiqlash", callback_data=f"approve_{payment['id']}")],
                            [InlineKeyboardButton("❌ Rad etish", callback_data=f"reject_{payment['id']}")]
                        ]
                        reply_markup = InlineKeyboardMarkup(keyboard)
                        
                        logger.info(f"Sending notification to admin {self.admin_id}")
                        await context.bot.send_photo(
                            chat_id=int(self.admin_id),
                            photo=file_bytes,
                            caption=f"""🔔 Yangi to'lov:

Foydalanuvchi: {user.first_name} (@{user.username})
Telegram ID: {user.id}
Summa: {self.resume_price} so'm
Resume ID: {context.user_data['payment_resume_id']}
To'lov ID: {payment['id']}""",
                            reply_markup=reply_markup
                        )
                        logger.info("Admin notification sent")
                    
                    # Send confirmation message to user
                    await update.message.reply_text(
                        "✅ To'lov cheki qabul qilindi!\n\n"
                        "⏳ Iltimos, admin to'lovingizni tasdiqlaguncha kutib turing.\n\n"
                        "To'lov tasdiqlangandan so'ng sizga watermarksiz resume PDF avtomatik yuboriladi.\n\n"
                        "⏱ Odatda bu jarayon bir necha daqiqa davom etadi."
                    )
                    logger.info("Confirmation sent to user")
                else:
                    logger.error(f"Failed to create payment: {resp.status}")
                    await update.message.reply_text(
                        "❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring."
                    )
        
        # Don't delete payment_resume_id - keep it in case user wants to send another receipt
        # del context.user_data['payment_resume_id']
    
    async def handle_admin_action(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        query = update.callback_query
        await query.answer()
        
        action, payment_id = query.data.split('_', 1)
        logger.info(f"Admin action: {action} for payment {payment_id}")
        
        async with aiohttp.ClientSession() as session:
            if action == "approve":
                logger.info(f"Approving payment {payment_id}")
                # Approve payment (no auth needed for this internal call)
                async with session.put(f"{API_URL}/payments/{payment_id}/approve") as resp:
                    logger.info(f"Approve response status: {resp.status}")
                    if resp.status == 200:
                        # Get payment details to find resume and user
                        async with session.get(f"{API_URL}/payments") as payments_resp:
                            if payments_resp.status == 200:
                                payments = await payments_resp.json()
                                payment = next((p for p in payments if p['id'] == payment_id), None)
                                
                                if payment:
                                    logger.info(f"Found payment: {payment}")
                                    # Send clean PDF to user
                                    resume_id = payment['resume_id']
                                    user_id = int(payment['user_id'])
                                    
                                    logger.info(f"Downloading clean PDF for resume {resume_id}")
                                    # Download clean PDF (without watermark)
                                    async with session.get(f"{API_URL}/resumes/{resume_id}/pdf?watermark=false") as pdf_resp:
                                        logger.info(f"PDF response status: {pdf_resp.status}")
                                        if pdf_resp.status == 200:
                                            pdf_bytes = await pdf_resp.read()
                                            logger.info(f"PDF size: {len(pdf_bytes)} bytes")
                                            
                                            # Send to user
                                            logger.info(f"Sending PDF to user {user_id}")
                                            await context.bot.send_document(
                                                chat_id=user_id,
                                                document=pdf_bytes,
                                                filename=f"resume_professional.pdf",
                                                caption="✅ To'lovingiz tasdiqlandi!\n\nWatermarksiz professional resume tayyor. E'tiboringiz uchun rahmat!"
                                            )
                                            logger.info("PDF sent successfully")
                                            
                                            # Update admin message
                                            await query.edit_message_caption(
                                                caption=query.message.caption + "\n\n✅ TASDIQLANGAN - Clean PDF yuborildi"
                                            )
                                        else:
                                            logger.error(f"Failed to download PDF: {pdf_resp.status}")
                                            await query.edit_message_caption(
                                                caption=query.message.caption + "\n\n⚠️ TASDIQLANGAN - PDF yuborishda xatolik"
                                            )
                                else:
                                    logger.error(f"Payment {payment_id} not found in list")
                                    await query.edit_message_caption(
                                        caption=query.message.caption + "\n\n❌ To'lov ma'lumotlari topilmadi"
                                    )
                            else:
                                logger.error(f"Failed to get payments: {payments_resp.status}")
                    else:
                        logger.error(f"Failed to approve payment: {resp.status}")
            
            elif action == "reject":
                logger.info(f"Rejecting payment {payment_id}")
                async with session.put(f"{API_URL}/payments/{payment_id}/reject") as resp:
                    if resp.status == 200:
                        # Get payment to notify user
                        async with session.get(f"{API_URL}/payments") as payments_resp:
                            if payments_resp.status == 200:
                                payments = await payments_resp.json()
                                payment = next((p for p in payments if p['id'] == payment_id), None)
                                
                                if payment:
                                    user_id = int(payment['user_id'])
                                    # Notify user
                                    await context.bot.send_message(
                                        chat_id=user_id,
                                        text="❌ Kechirasiz, to'lovingiz rad etildi. Iltimos, to'lov chekini qayta tekshiring va qayta yuboring."
                                    )
                        
                        await query.edit_message_caption(
                            caption=query.message.caption + "\n\n❌ RAD ETILGAN"
                        )
    
    async def load_settings(self):
        """Load settings from database"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{API_URL}/settings") as resp:
                    if resp.status == 200:
                        settings = await resp.json()
                        self.bot_token = settings.get('bot_token')
                        self.admin_id = settings.get('admin_telegram_id')
                        self.payment_card = settings.get('payment_card')
                        self.resume_price = settings.get('resume_price', 15000.0)
        except Exception as e:
            logger.error(f"Error loading settings: {e}")
    
    def run(self, token: str, admin_id: str, payment_card: str, price: float):
        """Run the bot"""
        self.bot_token = token
        self.admin_id = admin_id
        self.payment_card = payment_card
        self.resume_price = price
        
        application = Application.builder().token(token).build()
        
        # Conversation handler
        conv_handler = ConversationHandler(
            entry_points=[CommandHandler('resume', self.start_resume)],
            states={
                FULL_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_full_name)],
                PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_phone)],
                EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_email)],
                PROFESSION: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_profession)],
                SKILLS: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_skills)],
                EXPERIENCE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_experience)],
                EDUCATION: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_education)],
                LANGUAGES: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_languages)],
                ADDITIONAL: [
                    MessageHandler(filters.TEXT & ~filters.COMMAND, self.get_additional),
                    CommandHandler('skip', self.skip_additional)
                ],
                CONFIRM: [CallbackQueryHandler(self.create_resume)]
            },
            fallbacks=[CommandHandler('start', self.start)]
        )
        
        application.add_handler(CommandHandler('start', self.start))
        application.add_handler(conv_handler)
        application.add_handler(CallbackQueryHandler(self.handle_payment_request, pattern=r"^remove_watermark_"))
        application.add_handler(CallbackQueryHandler(self.handle_admin_action, pattern=r"^(approve|reject)_"))
        application.add_handler(MessageHandler(filters.PHOTO, self.handle_receipt_image))
        
        logger.info("Bot started...")
        application.run_polling()

if __name__ == "__main__":
    bot = ResumeBot()
    
    # Get settings from environment or database
    token = os.getenv('BOT_TOKEN')
    admin_id = os.getenv('ADMIN_TELEGRAM_ID')
    payment_card = os.getenv('PAYMENT_CARD', '8600 1234 5678 9012')
    price = float(os.getenv('RESUME_PRICE', '15000'))
    
    if token and admin_id:
        bot.run(token, admin_id, payment_card, price)
    else:
        logger.error("BOT_TOKEN and ADMIN_TELEGRAM_ID must be set in environment")