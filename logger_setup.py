import logging
import os
from logging.handlers import RotatingFileHandler

LOGS_DIR = "logs"
os.makedirs(LOGS_DIR, exist_ok=True)

# Ротация: максимум 5 МБ на файл, хранить 5 старых копий
app_handler = RotatingFileHandler(
    os.path.join(LOGS_DIR, "app.log"),
    maxBytes=5 * 1024 * 1024,
    backupCount=3,
    encoding="utf-8"
)

bot_handler = RotatingFileHandler(
    os.path.join(LOGS_DIR, "bot.log"),
    maxBytes=5 * 1024 * 1024,
    backupCount=3,
    encoding="utf-8"
)

console_handler = logging.StreamHandler()

formatter = logging.Formatter(
    fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
app_handler.setFormatter(formatter)
bot_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

app_logger = logging.getLogger("app")
app_logger.setLevel(logging.INFO)
app_logger.addHandler(app_handler)
app_logger.addHandler(console_handler)

bot_logger = logging.getLogger("bot")
bot_logger.setLevel(logging.INFO)
bot_logger.addHandler(bot_handler)
bot_logger.addHandler(console_handler)
