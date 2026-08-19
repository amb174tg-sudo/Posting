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
    "@AdultWorld_doska",
    "@Minnieadult",
    "@stendoff_chati",
    "@NFTchatlink",
    "@tradesellnft",
    "@temki_schemki",
    "@temshiki_traffic",
]

POSTS = [
    """🔥 НАЧНИ ЗАРАБАТЫВАТЬ СЕЙЧАС! 🔥

❗AMB TEAM открывает набор на обучение!

❓Устал от рутины и мечтаешь жить лучше чем 90% страны? Хочешь сам управлять своим доходом и временем? Присоединяйся к нам СКАУТОМ и открой путь к финансовой свободе!

❗Что ждет тебя в AMB TEAM:

⭕ Высокий доход, который зависит ТОЛЬКО от тебя! Больше усилий – больше денег на твои мечты: путешествия, дорогие покупки, лучшая жизнь!
⭕ Абсолютная свобода графика! Работаешь, когда и где угодно. Твоя жизнь, твои правила!
⭕ Старт карьеры без опыта! Мы инвестируем в тебя – полное обучение с нуля, чтобы ты стал настоящим профи и начал зарабатывать по-крупному.
⭕ Еженедельные выплаты! Чувствуй финансовую стабильность и уверенность каждый день.
⭕ Элитная поддержка и наставничество! Ты не просто работаешь, ты растешь вместе с командой единомышленников, нацеленных на успех.
⭕ Работай из любой точки мира! Твой офис – там, где ты хочешь.

❗Хватит ждать! Возьми свою судьбу в свои руки и начни строить жизнь своей мечты СЕЙЧАС!

⚜️ Готов работать и зарабатывать? - пиши в личку @tanyaseqwbeach""",
    """⚜️ИЩУ ТИМЛИДЕРОВ⚜️

❗  Вакансия: тимлид скаутов  


⭕ карьерный рост и возможность получить недельную ставку
⭕ выплаты каждую неделю
⭕ обучение с 0, опыт не обязателен
⭕ График 6/1 
❌ Вериф не нужен
❌ Опыт 

❗ЧТО МЫ ДАЕМ:

🔥Выплата 50$ за каждого обученного скаута
🔥куча оферов, для вебки, of / fansly / loyal / manyvids
🔥% от тотала моделей скаутов 

❗ЧТО ТРЕБУЕТСЯ ОТ ТЕБЯ:

📦 Ответственность и целеустремленность 
📦 Умение управлять скаутами и мотивировать 


Заинтересовало? Остались вопросы?
Пиши - @tanyaseqwbeach""",
]

INTERVAL_HOURS = 2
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
