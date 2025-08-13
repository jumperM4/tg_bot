# Telegram Fact Bot

## Запуск без Docker
1. Создай `.env` с токеном бота.
2. Установи зависимости:
   ```bash
   pip install -r requirements.txt

## Запуск
python bot.py

## Запуск в Docker
docker build -t fact-bot .
docker run --env-file .env fact-bot

## docker-compose.yml
docker-compose up -d --build

## Логи 
docker logs fact-bot