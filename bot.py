import asyncio
import random
import time
import os
from telethon import TelegramClient

# ====== НАСТРОЙКИ ======
api_id = int(os.environ.get("API_ID", 123456))
api_hash = os.environ.get("API_HASH", "твой_api_hash")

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
    await client.start()
    
    while True:
        print(f"\n📨 Рассылка в {time.strftime('%H:%M:%S')}")
        await send_all()
        print(f"⏳ Следующая через {INTERVAL_HOURS} ч...")
        await asyncio.sleep(INTERVAL_HOURS * 3600)

asyncio.run(main())
