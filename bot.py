import asyncio
import random # Добавлен импорт random
import time
import os
from telethon import TelegramClient
from telethon.sessions import StringSession
# Импортируем специфичные ошибки Telethon для лучшей обработки
from telethon.errors import FloodWaitError, UserChannelsTooMuchError, PeerIdInvalidError, ChannelPrivateError, UsernameNotOccupiedError, PeerFloodError

# ====== НАСТРОЙКИ ======
apiid = int(os.environ.get("APIID", 3672828))
apihash = os.environ.get("APIHASH", "eb06d4abfb5dc3c662f3e82a8b8f2d1f")
SESSIONSTRING = os.environ.get("SESSIONSTRING", "")
PHONE = "+16728905352"  # ← номер тела (используется только при первом запуске, если SESSION_STRING пуст)

CHATS = [
    "@coredesk",
    "@AdultWorld_doska",
    "@Minnieadult",
    "@stendoff_chati",
    "@NFTchatlink",
    "@tradesellnft",
    "@temki_schemki",
    "@temshiki_traffic",
    "@DinoDesk",
    "@mediabuyin_g",
    "@tovarka_temki",
    "@acaagawgfwa",
    "@only_fasly",
    "@nikodesk",
    "@WORK_CHAT2",
    "@earnings_chemes",
    "@black_only_desk",
    "@dropmyfans",
    "@midnightdesk",
    "@devil_desk",
    "@Adult_platform",
    "@jobospherechat",
    "@Temkichat111",
    "@adult_promo_community",
    "@TeamUnityAdult",
    "@unholy_desk",
    "@SugarDesk",
    "@durov_lab",
    "@networkingallwelcome",
    "@rabotadoma_24chat",
    "@qvay_desk",
    "@CrocoDesk",
    "@NoMinOnFree",
    "@SCROOGE_EASY",
    "@Kiss_doska",
    "@adult_crow",
    "@testttinggroup",
    "@freelanceworkrabota",
    "@allfucking_chat",
    "@Workers_Desk",
    "@adszavety",
    "@Vzaimno_PPR_CHAT",
    "@coredesk",
    "@groupworkz1",
    "@temkkkkaau",
    "@camweboard",
    "@Club_91_Prediction_vip",
    "@onlydeskadult",
    "@TeamUnityWow",
    "@Market_Desk",
    "@temka_msc",
]

# Исправлено: POSTS теперь является корректным списком строк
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
PAUSE = 15 # Пауза между отправкой сообщений в разные чаты
SKIP_NIGHT = True
NIGHTSTARTHOUR = 23 # 23:00
NIGHTENDHOUR = 7    # 07:00
# =======================

# Используем сессию, если она есть, или обычную
if SESSION_STRING:
    client = TelegramClient(StringSession(SESSIONSTRING), apiid, api_hash)
else:
    client = TelegramClient('session', apiid, apihash)

# Глобальный кэш для разрешенных сущностей чатов (ID)
# Это предотвращает многократный вызов client.get_entity(chat) с юзернеймом.
resolvedchatentities = {}

async def resolveallchats():
    """
    Предварительно разрешает юзернеймы всех чатов в их сущности (ID) и кэширует их.
    Это значительно ускоряет работу, избегая ResolveUsernameRequest в основном цикле.
    """
    print("\n⚡️ Предварительное разрешение юзернеймов чатов...")
    temp_chats = list(CHATS) # Работаем с копией, чтобы не изменять список во время итерации
    global CHATS # Объявляем, что будем изменять глобальный CHATS
    CHATS = [] # Очищаем список, будем добавлять только доступные
for chatusername in tempchats:
        if chatusername in resolvedchat_entities:
            CHATS.append(chat_username) # Если уже в кэше, добавляем в новый список
            continue
            
        try:
            entity = await client.getentity(chatusername)
            resolvedchatentities[chat_username] = entity
            CHATS.append(chat_username) # Добавляем в список только успешно разрешенные
            print(f"  ✅ Разрешен: {chat_username} -> ID {entity.id}")
        except UsernameNotOccupiedError:
            print(f"  ⚠️ Пропущен (юзернейм не найден): {chat_username}")
        except ChannelPrivateError:
            print(f"  ⚠️ Пропущен (приватный канал, нет доступа или бот не участник): {chat_username}")
        except PeerIdInvalidError:
            print(f"  ⚠️ Пропущен (недействительный ID/юзернейм): {chat_username}")
        except UserChannelsTooMuchError:
            print(f"  ⚠️ Пропущен (достигнут лимит каналов для пользователя): {chat_username}")
        except FloodWaitError as e:
            print(f"  🚨 FloodWaitError при разрешении {chat_username}. Жду {e.seconds} сек.")
            await asyncio.sleep(e.seconds + 5) # Ждем чуть дольше
            # После ожидания попробуем еще раз разрешить
            try:
                entity = await client.getentity(chatusername)
                resolvedchatentities[chat_username] = entity
                CHATS.append(chat_username)
                print(f"  ✅ Разрешен после FloodWait: {chat_username} -> ID {entity.id}")
            except Exception as retry_e:
                print(f"  ❌ Повторная попытка разрешения {chatusername} не удалась: {type(retrye)._name_}: {retry_e}")
        except Exception as e:
            print(f"  ❌ Общая ошибка при разрешении {chatusername}: {type(e)._name__}: {e}")
    
    print(f"⚡️ Готово. Всего {len(CHATS)} доступных чатов для рассылки.")

async def send_all():
    """
    Перемешивает список доступных чатов и отправляет в них случайное сообщение.
    Использует предварительно разрешенные сущности чатов.
    """
    
    if not CHATS:
        print("⚠️ Нет доступных чатов для рассылки. Пропускаю текущий цикл.")
        return

    random.shuffle(CHATS) # Перемешиваем только доступные чаты
    
    chatstoprocessinthis_cycle = list(CHATS) # Копия для итерации, чтобы можно было изменять глобальный CHATS
    
    for i, chatusername in enumerate(chatstoprocessinthiscycle, 1):
        entity = resolvedchatentities.get(chat_username)
        if not entity:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ❌ {chatusername}: Сущность не найдена в кэше. Пропускаю.")
            continue
try:
            text = random.choice(POSTS)
            await client.send_message(entity, text)
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ✅ {time.strftime('%H:%M')} → {chatusername}")
        except FloodWaitError as e:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] 🚨 FloodWaitError для {chatusername}. Жду {e.seconds} секунд.")
            await asyncio.sleep(e.seconds + PAUSE) # Ждем + дополнительная пауза
            continue # Переходим к следующему чату после ожидания
        except PeerFloodError:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ❌ {chatusername}: PeerFloodError! Слишком много сообщений этому чату. Пропускаю.")
            # Возможно, стоит удалить чат из списка, если такое происходит часто
        except ChannelPrivateError:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ❌ {chatusername}: Канал стал приватным или бот был удален. Удаляю из списка для рассылки.")
            if chatusername in resolvedchat_entities:
                del resolvedchatentities[chat_username]
            global CHATS # Необходимо для изменения глобального списка
            CHATS.remove(chat_username) # Удаляем из активного списка
        except PeerIdInvalidError:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ❌ {chatusername}: Недействительный ID пира. Пропускаю и удаляю.")
            if chatusername in resolvedchat_entities:
                del resolvedchatentities[chat_username]
global CHATS
            CHATS.remove(chat_username)
        except Exception as e:
            print(f"[{i}/{len(chatstoprocessinthiscycle)}] ❌ Неизвестная ошибка отправки в {chatusername}: {type(e)._name_}: {e}")
        
        await asyncio.sleep(PAUSE) # Пауза между отправками в разные чаты

async def main():
    print("🚀 Бот запущен!")
    
    # ВОТ ТУТ МОЯ ПРАВКА: теперь start() вызывается один раз.
    # Если SESSION_STRING пуст, он запросит номер телефона для авторизации.
    # Если SESSION_STRING есть, он просто использует его.
    await client.start(phone=PHONE if not SESSION_STRING else None)
    
    # Если сессии нет (первый запуск), выводим её, чтобы скопировать
    if not SESSION_STRING:
        string = client.session.save()
        print(f"✅ ВОТ ТВОЯ СЕССИЯ (скопируй и вставь в Railway/переменные окружения):\n{string}")
    
    me = await client.get_me()
    print(f"✅ Залогинился как {me.username or me.first_name}")
    
    # Предварительно разрешаем все чаты перед началом основного цикла рассылки
    await resolveallchats()

    while True:
        # Проверяем ночь один раз перед началом цикла рассылки
        if SKIP_NIGHT:
            currenthour = time.localtime().tmhour
            if NIGHTSTARTHOUR <= currenthour or currenthour < NIGHTENDHOUR:
                # Вычисляем, сколько нужно ждать до утра
                if currenthour >= NIGHTSTART_HOUR: # Если сейчас после 23:00
                    hourstowait = (24 - currenthour) + NIGHTEND_HOUR
                else: # Если сейчас до 07:00
                    hourstowait = NIGHTENDHOUR - current_hour
                
                print(f"🌙 Ночь ({currenthour:02d}:00). Жду до {NIGHTENDHOUR:02d}:00 утра ({hoursto_wait} ч)...")
                await asyncio.sleep(hourstowait * 3600)
                print(f"☀️ Утро, продолжаю работу.")

        print(f"\n📨 Начинаю рассылку в {time.strftime('%H:%M:%S')}")
        await send_all()
        
        print(f"⏳ Рассылка завершена. Следующая через {INTERVAL_HOURS} ч...")
        await asyncio.sleep(INTERVAL_HOURS * 3600)
if _name_ == '_main_':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Бот остановлен пользователем.")
    except Exception as e:
        print(f"🚨 Критическая ошибка в главном исполняемом блоке: {type(e)._name_}: {e}")
    finally:
        if client.is_connected():
            print("🔌 Отключаюсь от Telegram...")
            asyncio.run(client.disconnect()) # Отключаем клиента
            print("Отключено.")


