from telegram import BotCommand, ReplyKeyboardMarkup, KeyboardButton

# --- Вариант 1: Кнопки вместо клавиатуры (ReplyKeyboardMarkup) ---

# Определяем, какие кнопки будут на клавиатуре. 
# Каждый элемент списка - это один ряд кнопок.
REPLY_KEYBOARD = [
    ["/start", "/help"],  # Первый ряд
    ["/about"],           # Второй ряд
]

# Создаем объект клавиатуры для отправки пользователю
REPLY_MARKUP = ReplyKeyboardMarkup(REPLY_KEYBOARD, resize_keyboard=True, one_time_keyboard=False)


# --- Вариант 2: Команды для кнопки "Меню" ---

# Список команд, которые будут видны в меню
BOT_COMMANDS = [
    BotCommand("start", "🚀 Запустить бота"),
    BotCommand("help", "ℹ️ Помощь"),
    BotCommand("about", "🤖 О боте"),
]