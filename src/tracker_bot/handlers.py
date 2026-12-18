import httpx
from telegram import Update
from telegram.ext import ContextTypes

from tracker_bot.api_client import create_expense
from tracker_bot.exceptions.parsing import InsufficientArgsError, InvalidAmountError
from tracker_bot.parser import parse_expense


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text="I'm a bot, please talk to me!"
    )


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text=update.message.text
    )


async def caps(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text_in_caps = " ".join(context.args).upper()
    await context.bot.send_message(chat_id=update.effective_chat.id, text=text_in_caps)


async def greet(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text=f"Hello, {update.message.from_user.name}! Nice to meet you!",
    )


async def get_chat_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text=f"Chat ID: {update.effective_chat.id}"
    )


async def add_expense(update: Update, context: ContextTypes.DEFAULT_TYPE):
    raw_message = update.message.text
    time = update.effective_message.date.isoformat()
    result_text = ""
    # Assuming the message format is: /add name amount spent_at payment_method notes
    try:
        expense = parse_expense(raw_message, time)
        response = await create_expense(
            expense["name"],
            expense["amount"],
            expense["spent_at"],
            expense.get("payment_method", "bank"),
            expense.get("notes", None),
        )

    except (InsufficientArgsError, InvalidAmountError) as e:
        result_text = f"Failed to add expense. Error: {e.args[0]}"
    except httpx.HTTPStatusError as exc:
        result_text = f"Failed to add expense. Error: {exc.response.text if exc.response else str(exc)}"
    except httpx.ConnectError as exc:
        result_text = "API unreachable."
    else:
        result_text = "Successfully added an expense!"

    await context.bot.send_message(chat_id=update.effective_chat.id, text=result_text)
