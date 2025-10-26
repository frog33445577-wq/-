import logging
from telegram import Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)

# Статусы, подтверждающие членство в канале
MEMBER_STATUSES = {"creator", "administrator", "member"}

async def check_subscription(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Проверяет, подписан ли пользователь на все каналы из конфига."""
    # Отвечаем на callback, чтобы убрать "часики" с кнопки
    await update.callback_query.answer()

    user_id = update.effective_user.id
    channels = context.bot_data.get("channels", [])

    try:
        for channel in channels:
            channel_id = channel['id']
            member = await context.bot.get_chat_member(chat_id=channel_id, user_id=user_id)
            
            if member.status not in MEMBER_STATUSES:
                await update.callback_query.message.reply_text(
                    f"Вы не подписаны на канал «{channel['name']}». Пожалуйста, подпишитесь и попробуйте снова."
                )
                return # Прерываем проверку

        # Если все проверки пройдены
        context.user_data['subscribed'] = True
        await update.callback_query.message.reply_text(
            "Отлично! Спасибо за подписку. Теперь я готов к работе и буду повторять ваши сообщения."
        )

    except Exception as e:
        logger.error(f"Ошибка при проверке подписки для user {user_id}: {e}")
        await update.callback_query.message.reply_text(
            "Произошла ошибка. Убедитесь, что я являюсь администратором во всех каналах, и попробуйте снова."
        )