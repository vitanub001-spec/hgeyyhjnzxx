import os

from telegram import Update
from telegram.error import Conflict
from telegram.ext import Application, ContextTypes, MessageHandler, filters


async def reply_poavle(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if update.effective_message is None:
        return
    await update.effective_message.reply_text("поавле")


def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit(
            "BOT_TOKEN не задан.\n"
            "- В Replit: добавь секрет/переменную окружения BOT_TOKEN\n"
            "- Локально: создай .env и положи туда BOT_TOKEN=...\n"
        )

    app = Application.builder().token(token).build()
    app.add_handler(MessageHandler(filters.ALL, reply_poavle))
    try:
        app.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=True)
    except Conflict:
        raise SystemExit(
            "Ошибка Telegram: уже запущена другая копия бота (Conflict: other getUpdates request).\n"
            "Останови другие запуски бота с этим токеном и попробуй снова."
        )


if __name__ == "__main__":
    main()

