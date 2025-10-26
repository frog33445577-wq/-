import json
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler

# Импортируем наши обработчики
from handlers.start import start
from handlers.echo import echo
from handlers.check_subscription import check_subscription

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

def load_config():
    """Загружает токен и каналы из config.json."""
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
            return config['telegram_token'], config['channels']
    except FileNotFoundError:
        logger.critical("Файл config.json не найден! Бот не может быть запущен.")
    except KeyError as e:
        logger.critical(f"В файле config.json отсутствует обязательный ключ: {e}. Бот не может быть запущен.")
    except json.JSONDecodeError:
        logger.critical("Ошибка синтаксиса в файле config.json. Проверьте запятые и кавычки. Бот не может быть запущен.")
    return None, None

def main():
    """Основная функция запуска бота."""
    token, channels = load_config()
    if not token or not channels:
        return

    application = Application.builder().token(token).build()

    # Сохраняем каналы в глобальный контекст бота
    application.bot_data["channels"] = channels
    logger.info(f"Загружено {len(channels)} каналов для проверки.")

    # Регистрация обработчиков
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(check_subscription, pattern="^check_subscription$"))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    logger.info("Бот запускается...")
    application.run_polling()

if __name__ == '__main__':
    main()