import logging
import os

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)

from tracker_bot.handlers import add_expense, caps, echo, get_chat_id, greet, start

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]

if __name__ == "__main__":
    application = ApplicationBuilder().token(f"{TELEGRAM_BOT_TOKEN}").build()

    start_handler = CommandHandler("start", start)
    echo_handler = MessageHandler(filters.TEXT & (~filters.COMMAND), echo)
    caps_handler = CommandHandler("caps", caps)
    greet_handler = CommandHandler("greet", greet)
    get_chat_id_handler = CommandHandler("get_chat_id", get_chat_id)
    add_expense_handler = CommandHandler("add", add_expense)

    application.add_handler(start_handler)
    application.add_handler(echo_handler)
    application.add_handler(caps_handler)
    application.add_handler(greet_handler)
    application.add_handler(get_chat_id_handler)
    application.add_handler(add_expense_handler)

    application.run_polling()
