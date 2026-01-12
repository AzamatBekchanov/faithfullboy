#!/bin/bash
cd /app/backend
export BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4"
export ADMIN_TELEGRAM_ID="173164531"
export PAYMENT_CARD="5614681900051172"
export RESUME_PRICE="15000"
export BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api"

python telegram_bot.py
