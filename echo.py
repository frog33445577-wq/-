from telegram import Update
from telegram.ext import ContextTypes

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Повторяет сообщение, если есть подписка, или напоминает о ней."""
    if context.user_data.get('subscribed'):
        await update.message.reply_text(update.message.text)
    else:
        await update.message.reply_text(
            "Чтобы я начал работать, вам нужно подписаться на каналы. "
            "Отправьте команду /start, чтобы увидеть список каналов и кнопку проверки."
        )