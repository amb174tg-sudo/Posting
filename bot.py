import asyncio
import random
import time
import os
from telethon import TelegramClient
from telethon.sessions import StringSession
from telethon.errors import FloodWaitError, UserChannelsTooMuchError, PeerIdInvalidError, ChannelPrivateError, UsernameNotOccupiedError, PeerFloodError

# ====== НАСТРОЙКИ ======
apiid = int(os.environ.get("APIID", 3672828))
apihash = os.environ.get("APIHASH", "eb06d4abfb5dc3c662f3e82a8b8f2d1f")
SESSIONSTRING = os.environ.get("SESSIONSTRING", "")
PHONE = "+16728905352" # ← номер тела (используется только при первом запуске, если SESSION_STRING пуст)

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
    # Добавьте другие юзернеймы чатов или их ID сюда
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
    # Добавьте свои сообщения для рассылки сюда
]

INTERVAL_HOURS = 2   # Интервал между рассылками в часах
PAUSE = 15           # Пауза между отправкой сообщений в разные чаты в секундах
SKIP_NIGHT = True    # Пропускать ли рассылку ночью
NIGHTSTARTHOUR = 23  # Час начала ночи (с 23:00)
NIGHTENDHOUR = 7     # Час окончания ночи (до 07:00)
# =======================

# Используем сессию, если она есть, или обычную
if SESSIONSTRING:
    client = TelegramClient(StringSession(SESSIONSTRING), apiid, apihash)
else:
    client = TelegramClient('session', apiid, apihash)

# Глобальный кэш для разрешенных сущностей чатов (ID)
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
    for chatusername in temp_chats:
        if chatusername in resolvedchatentities:
            CHATS.append(chatusername) # Если уже в кэше, добавляем в новый список
            continue
            
        try:
            entity = await client.get_entity(chatusername)
            resolvedchatentities[chatusername] = entity
            CHATS.append(chatusername) # Добавляем в список только успешно разрешенные
            print(f"  ✅ Разрешен: {chatusername} -> ID {entity.id}")
        except UsernameNotOccupiedError:
            print(f"  ⚠️ Пропущен (юзернейм не найден): {chatusername}")
        except ChannelPrivateError:
            print(f"  ⚠️ Пропущен (приватный канал, нет доступа или бот не участник): {chatusername}")
        except PeerIdInvalidError:
            print(f"  ⚠️ Пропущен (недействительный ID/юзернейм): {chatusername}")
        except UserChannelsTooMuchError:
            print(f"  ⚠️ Пропущен (достигнут лимит каналов для пользователя): {chatusername}")
        except FloodWaitError as e:
            print(f"  🚨 FloodWaitError при разрешении {chatusername}. Жду {e.seconds} сек.")
            await asyncio.sleep(e.seconds + 5) # Ждем чуть дольше
            # После ожидания попробуем еще раз разрешить
            try:
                entity = await client.get_entity(chatusername)
                resolvedchatentities[chatusername] = entity
                CHATS.append(chatusername)
                print(f"  ✅ Разрешен после FloodWait: {chatusername} -> ID {entity.id}")
            except Exception as retry_e:
                print(f"  ❌ Повторная попытка разрешения {chatusername} не удалась: {type(retry_e).__name__}: {retry_e}")
        except Exception as e:
            print(f"  ❌ Общая ошибка при разрешении {chatusername}: {type(e).__name__}: {e}")
    print(f"⚡️ Готово. Всего {len(CHATS)} доступных чатов для рассылки.")

async def send_all():
    """
    Перемешивает список доступных чатов и отправляет в них случайное сообщение.
    Использует предварительно разрешенные сущности чатов.
    """

    if not CHATS:
        print("⚠️ Нет доступных чатов для рассылки. Пропускаю текущий цикл.")
        return

    if not POSTS: # Добавлена проверка на пустой список сообщений
        print("⚠️ Список сообщений (POSTS) пуст. Нечего отправлять.")
        return

    random.shuffle(CHATS) # Перемешиваем только доступные чаты

    for i, chat_username in enumerate(CHATS, 1):
        entity = resolvedchatentities.get(chat_username) # Использование глобального словаря resolvedchatentities
        if not entity:
            print(f"[{i}/{len(CHATS)}] ❌ {chat_username}: Сущность не найдена в кэше. Пропускаю.")
            continue

        try:
            text = random.choice(POSTS)
            await client.send_message(entity, text)
            print(f"[{i}/{len(CHATS)}] ✅ {time.strftime('%H:%M')} → {chat_username}")
        except FloodWaitError as e:
            print(f"[{i}/{len(CHATS)}] 🚨 FloodWaitError для {chat_username}. Жду {e.seconds} секунд.")
            await asyncio.sleep(e.seconds + 5)
        except PeerFloodError:
            print(f"[{i}/{len(CHATS)}] ❌ {chat_username}: PeerFloodError! Слишком много сообщений этому чату. Пропускаю.")
        except ChannelPrivateError:
            print(f"[{i}/{len(CHATS)}] ❌ {chat_username}: Канал стал приватным или бот был удален. Удаляю из списка для рассылки.")
            global CHATS # Необходимо для изменения глобального списка
            if chat_username in CHATS: # Проверяем, существует ли элемент перед удалением
                CHATS.remove(chat_username) # Удаляем из активного списка
            if chat_username in resolvedchatentities: # Также удаляем из кэша
                del resolvedchatentities[chat_username]
        except PeerIdInvalidError:
            print(f"[{i}/{len(CHATS)}] ❌ {chat_username}: Недействительный ID пира. Пропускаю и удаляю.")
            global CHATS
            if chat_username in CHATS: # Проверяем, существует ли элемент перед удалением
                CHATS.remove(chat_username)
            if chat_username in resolvedchatentities: # Также удаляем из кэша
                del resolvedchatentities[chat_username]
        except Exception as e:
            print(f"[{i}/{len(CHATS)}] ❌ Неизвестная ошибка отправки в {chat_username}: {type(e).__name__}: {e}")

        await asyncio.sleep(PAUSE) # Пауза между отправками в разные чаты

async def main():
    """
    Основная функция для запуска клиента и планирования рассылок.
    """
    await client.start(phone=PHONE)
    print("\n🚀 Бот запущен!")

    # Генерируем session string, если ее не было
    if not SESSIONSTRING:
        session_string = client.session.save()
        print(f"\n🔑 Ваша SESSION_STRING для повторных запусков (скопируйте ее в переменную окружения SESSIONSTRING):")
        print(session_string)
        print("-" * 70)
        print("Внимание! При первом запуске и генерации SESSION_STRING может быть небольшая задержка перед первой рассылкой.")

    # Разрешаем все чаты перед началом рассылки
    await resolveallchats()

    while True:
        now = time.localtime()
        current_hour = now.tm_hour

        if SKIP_NIGHT and (NIGHTSTARTHOUR <= current_hour or current_hour < NIGHTENDHOUR):
            print(f"\n😴 Сейчас {time.strftime('%H:%M')}. Ночь, пропускаю рассылку. Следующая проверка через 1 час.")
            await asyncio.sleep(3600) # Проверяем каждый час, если ночь
            continue

        print(f"\n--- Запуск рассылки в {time.strftime('%Y-%m-%d %H:%M:%S')} ---")
        await send_all()
        print(f"--- Рассылка завершена. Следующая рассылка через {INTERVAL_HOURS} часов ---")
        await asyncio.sleep(INTERVAL_HOURS * 3600) # Ждем заданный интервал

if __name__ == '__main__':
    # Установка локали для корректного отображения времени, если это применимо
    try:
        import locale
        locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
    except locale.Error:
        print("Внимание: Не удалось установить локаль 'ru_RU.UTF-8'. Время может отображаться некорректно.")
    except ImportError:
        pass # locale не всегда доступен (например, в некоторых контейнерах)

    # Использование asyncio.run для запуска асинхронной функции main
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nБот остановлен пользователем.")
    except Exception as e:
        print(f"\n\nПроизошла фатальная ошибка: {type(e).__name__}: {e}")
    finally:
        if client.is_connected():
            print("Отключаюсь от Telegram...")
            asyncio.run(client.disconnect())
        print("Бот завершил работу.")
