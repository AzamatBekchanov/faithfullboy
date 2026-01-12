#!/usr/bin/env python3
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
import sys

load_dotenv()

async def get_settings_and_start_bot():
    """Get settings from database and start telegram bot"""
    # Connect to MongoDB
    mongo_url = os.environ['MONGO_URL']
    db_name = os.environ['DB_NAME']
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Get settings
    settings = await db.settings.find_one({}, {"_id": 0})
    
    if not settings:
        print("ERROR: No settings found in database. Please configure settings in admin panel first.")
        sys.exit(1)
    
    bot_token = settings.get('bot_token')
    admin_id = settings.get('admin_telegram_id')
    payment_card = settings.get('payment_card', '8600 1234 5678 9012')
    resume_price = settings.get('resume_price', 15000.0)
    
    if not bot_token or not admin_id:
        print("ERROR: Bot token or Admin Telegram ID not configured in settings.")
        print("Please go to Admin Panel -> Sozlamalar and configure:")
        print("  - Bot Token (from @BotFather)")
        print("  - Admin Telegram ID (from @userinfobot)")
        sys.exit(1)
    
    client.close()
    
    # Set environment variables for telegram_bot.py
    os.environ['BOT_TOKEN'] = bot_token
    os.environ['ADMIN_TELEGRAM_ID'] = str(admin_id)
    os.environ['PAYMENT_CARD'] = payment_card
    os.environ['RESUME_PRICE'] = str(resume_price)
    
    # Get backend URL
    backend_url = os.environ.get('REACT_APP_BACKEND_URL', 'http://localhost:8001')
    if not backend_url.endswith('/api'):
        backend_url = f"{backend_url}/api"
    os.environ['BACKEND_URL'] = backend_url
    
    print(f"✓ Settings loaded from database")
    print(f"✓ Bot Token: {bot_token[:10]}...")
    print(f"✓ Admin ID: {admin_id}")
    print(f"✓ Backend URL: {backend_url}")
    print(f"✓ Starting Telegram bot...")
    print("")
    
    # Import and run telegram bot
    from telegram_bot import ResumeBot
    bot = ResumeBot()
    bot.run(bot_token, admin_id, payment_card, resume_price)

if __name__ == "__main__":
    asyncio.run(get_settings_and_start_bot())
