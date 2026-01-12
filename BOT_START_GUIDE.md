# Telegram Bot ishga tushirish qo'llanmasi

## Usul 1: Terminal orqali (eng oson)

1. Yangi terminal oching
2. Quyidagi buyruqni ishga tushiring:

```bash
cd /app/backend && \
export BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" && \
export ADMIN_TELEGRAM_ID="173164531" && \
export PAYMENT_CARD="5614681900051172" && \
export RESUME_PRICE="15000" && \
export BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" && \
python telegram_bot.py
```

Bot ishga tushgach, quyidagini ko'rasiz:
```
INFO:__main__:Bot started...
```

## Usul 2: Screen session bilan (background)

```bash
screen -S telegram_bot
cd /app/backend
export BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4"
export ADMIN_TELEGRAM_ID="173164531"
export PAYMENT_CARD="5614681900051172"
export RESUME_PRICE="15000"
export BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api"
python telegram_bot.py
```

Screen'dan chiqish: `Ctrl+A` keyin `D`
Screen'ga qaytish: `screen -r telegram_bot`

## Usul 3: Nohup bilan (background, oddiy)

```bash
cd /app/backend && \
nohup sh -c 'export BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" && \
export ADMIN_TELEGRAM_ID="173164531" && \
export PAYMENT_CARD="5614681900051172" && \
export RESUME_PRICE="15000" && \
export BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" && \
python telegram_bot.py' > /var/log/telegram_bot.log 2>&1 &
```

Loglarni ko'rish:
```bash
tail -f /var/log/telegram_bot.log
```

## Bot ishlab turganini tekshirish

```bash
ps aux | grep telegram_bot.py | grep -v grep
```

Yoki loglarni ko'ring:
```bash
tail -20 /var/log/telegram_bot.log
```

## Bot to'xtatish

```bash
pkill -f telegram_bot.py
```

## Telegram'da sinab ko'ring

Bot ishga tushgach:
1. Telegram'da @jobprepuz_bot'ni (yoki sizning bot username'ingizni) qidiring
2. `/start` buyrug'ini yuboring
3. "Assalomu alaykum!" xabarini olishingiz kerak

## Muammolar

**Bot javob bermasa:**
- Backend API ishlab turganini tekshiring: `curl https://jobprepuz.preview.emergentagent.com/api/`
- Bot loglarini tekshiring: `tail -f /var/log/telegram_bot.log`
- Bot token to'g'riligini tekshiring @BotFather'da

**"Bot not found" xatosi:**
- Bot username to'g'ri ekanligini tekshiring
- @BotFather'da bot tokenini qayta tekshiring

---

## Qisqa buyruq (copy-paste)

```bash
cd /app/backend && BOT_TOKEN="7834375386:AAFPBO4dP7jpEP-en95Mf8KM0-oaH-CiFE4" ADMIN_TELEGRAM_ID="173164531" PAYMENT_CARD="5614681900051172" RESUME_PRICE="15000" BACKEND_URL="https://jobprepuz.preview.emergentagent.com/api" python telegram_bot.py
```
