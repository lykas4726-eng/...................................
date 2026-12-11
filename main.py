"""Лабораторна робота 7. Echo-бот для Telegram.

Бот повторює (відправляє назад) будь-яке текстове повідомлення користувача.
Токен зберігається у файлі .env і завантажується бібліотекою python-dotenv,
тому в коді та в репозиторії його немає.

Запуск:  python main.py
"""
import os
import sys

import telebot
from dotenv import load_dotenv


def get_token() -> str:
    """Читає токен бота зі змінної оточення BOT_TOKEN (файл .env)."""
    load_dotenv()  # підвантажує змінні з файлу .env у os.environ
    token = os.getenv("BOT_TOKEN")
    if not token:
        sys.exit("Помилка: не знайдено BOT_TOKEN. Створіть файл .env за зразком .env.example")
    return token


def create_bot() -> telebot.TeleBot:
    """Створює бота та реєструє обробники повідомлень."""
    bot = telebot.TeleBot(get_token())

    @bot.message_handler(commands=["start", "help"])
    def send_welcome(message):
        bot.reply_to(message, "Привіт! Я echo-бот: напиши мені щось, і я повторю це.")

    @bot.message_handler(func=lambda message: True, content_types=["text"])
    def echo(message):
        bot.send_message(message.chat.id, message.text)

    return bot


def main() -> None:
    """Точка входу програми."""
    bot = create_bot()
    print("Бот запущено. Для зупинки натисніть Ctrl+C.")
    bot.infinity_polling()


if __name__ == "__main__":
    main()
