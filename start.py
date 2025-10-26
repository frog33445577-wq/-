from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Отправляет приветствие и просьбу подписаться на каналы."""
    user = update.effective_user
    channels = context.bot_data.get("channels", [])

    # Создаем список текстовых ссылок для сообщения
    channel_links_text = ""
    for channel in channels:
        # Формируем красивую ссылку HTML
        channel_links_text += f"➡️ <a href='{channel['link']}'>{channel['name']}</a>\n"

    # Создаем кнопку для проверки
    keyboard = [[InlineKeyboardButton("✅ Я подписался, проверить", callback_data="check_subscription")]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_html(
        f"Привет, {user.mention_html()}!\n\n"
        f"Для доступа к боту, пожалуйста, подпишитесь на наши каналы:\n\n"
        f"{channel_links_text}\n"
        f"Как подпишетесь — нажмите кнопку ниже.",
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )