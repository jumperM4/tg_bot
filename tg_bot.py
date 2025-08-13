import os
import requests
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from logger_setup import app_logger, bot_logger

TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TOKEN:
    raise SystemExit("TELEGRAM_TOKEN не найден. Создайте файл .env с TELEGRAM_TOKEN=...")

FACT_APIS = {
    "history": "https://history.muffinlabs.com/date",
    "science": "https://uselessfacts.jsph.pl/random.json?language=en"
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot_logger.info(f"Команда /start от пользователя {update.effective_user.id}")
    await update.message.reply_text(
        "Привет! Я бот, который выдаёт интересные факты.\n"
        "Доступные команды:\n"
        "/fact_history — исторический факт\n"
        "/fact_science — научный факт"
    )

async def fact_history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot_logger.info(f"Запрос исторического факта от {update.effective_user.id}")
    try:
        resp = requests.get(FACT_APIS["history"], timeout=10)
        resp.raise_for_status()
        data = resp.json()
        events = data.get("data", {}).get("Events", [])
        if events:
            fact = random.choice(events)
            text = f"{fact['year']}: {fact['text']}"
        else:
            text = "Не удалось найти исторический факт."
        await update.message.reply_text(text)
        bot_logger.info("Исторический факт успешно отправлен.")
    except Exception as e:
        app_logger.error(f"Ошибка при получении исторического факта: {e}")
        await update.message.reply_text("Произошла ошибка при получении факта.")

async def fact_science(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bot_logger.info(f"Запрос научного факта от {update.effective_user.id}")
    try:
        resp = requests.get(FACT_APIS["science"], timeout=10)
        resp.raise_for_status()
        data = resp.json()
        fact = data.get("text", "Факт не найден.")
        await update.message.reply_text(fact)
        bot_logger.info("Научный факт успешно отправлен.")
    except Exception as e:
        app_logger.error(f"Ошибка при получении научного факта: {e}")
        await update.message.reply_text("Произошла ошибка при получении факта.")

def main():
    app_logger.info("Запуск Telegram-бота...")
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fact_history", fact_history))
    app.add_handler(CommandHandler("fact_science", fact_science))

    app_logger.info("Бот запущен и ожидает команды.")
    app.run_polling()

if __name__ == "__main__":
    main()
