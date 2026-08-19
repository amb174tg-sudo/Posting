import asyncio
import random
import time
import os
from telethon import TelegramClient
from telethon.sessions import StringSession

# ====== НАСТРОЙКИ ======
api_id = int(os.environ.get("API_ID", 3672828))
api_hash = os.environ.get("API_HASH", "eb06d4abfb5dc3c662f3e82a8b8f2d1f")
SESSION_STRING = os.environ.get("SESSION_STRING", "")
PHONE = "+16728905352"  # ← ВСТАВЬ СВОЙ НОМЕР

CHATS = [
    "@chat1",
    "@chat2",
    "@chat3",
]

POSTS = [
    "Привет всем! Это наш новый пост 🚀",
    "Привет друзья! Сегодня отличный день ✨",
]

INTERVAL_HOURS = 3
PAUSE = 15
SKIP_NIGHT = True
# =======================

# Используем сессию, если она есть, или обычную
if SESSION_STRING:
    client = TelegramClient(StringSession(SESSION_STRING), api_id, api_hash)
else:
    client = TelegramClient('session', api_id, api_hash)

async def send_all():
    random.shuffle(CHATS)
    
    for i, chat in enumerate(CHATS, 1):
        if SKIP_NIGHT:
            hour = time.localtime().tm_hour
            if hour >= 23 or hour < 7:
                print("🌙 Ночь. Жду утра...")
                await asyncio.sleep(8 * 3600)
        
        try:
            entity = await client.get_entity(chat)
            text = random.choice(POSTS)
            await client.send_message(entity, text)
            print(f"[{i}/{len(CHATS)}] ✅ {time.strftime('%H:%M')} → {chat}")
        except Exception as e:
            print(f"[{i}/{len(CHATS)}] ❌ {chat}: {e}")
        
        await asyncio.sleep(PAUSE)

async def main():
    print("🚀 Бот запущен!")
    
    # ВОТ ТУТ МОЯ ПРАВКА:
    await client.start(phone=PHONE)
    
    # Если сессии нет — выводим её, чтобы скопировать
    if not SESSION_STRING:
        string = client.session.save()
        print(f"✅ ВОТ ТВОЯ СЕССИЯ (скопируй и вставь в Railway):\n{string}")
    
    me = await client.get_me()
    print(f"✅ Залогинился как {me.username or me.first_name}")
    
    while True:
        print(f"\n📨 Рассылка в {time.strftime('%H:%M:%S')}")
        await send_all()
        print(f"⏳ Следующая через {INTERVAL_HOURS} ч...")
        await asyncio.sleep(INTERVAL_HOURS * 3600)

asyncio.run(main())
