# Лабораторна робота 7. Echo-бот (Telegram)

Бот відповідає тим самим текстом, який йому надіслали. Токен захищено через `python-dotenv`.

## Запуск
1. `python -m venv .venv` і активувати (`.venv\Scripts\activate` на Windows, `source .venv/bin/activate` на Linux/macOS)
2. `pip install -r requirements.txt`
3. Отримати токен у [@BotFather](https://t.me/BotFather) (`/newbot`)
4. Скопіювати `.env.example` у `.env` та вписати токен: `BOT_TOKEN=123456:ABC...`
5. `python main.py`

Файл `.env` додано до `.gitignore`, тому токен не потрапляє в репозиторій.

## Структура
- `main.py` – точка входу (`main()` + `if __name__ == "__main__"`)
- `requirements.txt` – залежності
- `.env.example` – зразок налаштувань
- `.gitignore` – ігнорує `.env`
