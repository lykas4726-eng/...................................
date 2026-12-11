"""Лабораторна робота 2. Консольна програма «Електронний щоденник».

Після введення правильних логіна та пароля користувач бачить усі свої оцінки,
а також кількість задовільних (5–12) та незадовільних (1–4) оцінок.
"""
import hashlib
from getpass import getpass

MAX_ATTEMPTS = 3
SATISFACTORY = range(5, 13)   # 5..12
UNSATISFACTORY = range(1, 5)  # 1..4


def hash_password(password: str) -> str:
    """Повертає SHA-256 хеш пароля (у відкритому вигляді паролі не зберігаємо)."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Імітація бази даних: логін -> пароль (хеш) та список оцінок
USERS = {
    "ivan":   {"password": hash_password("1111"),   "name": "Іван Петренко",     "grades": [12, 10, 8, 5, 11, 7]},
    "olena":  {"password": hash_password("qwerty"), "name": "Олена Коваль",      "grades": [9, 9, 12, 4, 6, 10, 3]},
    "andriy": {"password": hash_password("pass3"),  "name": "Андрій Шевченко",   "grades": [2, 4, 3, 5, 1, 7]},
    "maria":  {"password": hash_password("maria12"), "name": "Марія Бондаренко", "grades": [12, 12, 11, 10, 12]},
    "oleg":   {"password": hash_password("oleg_55"), "name": "Олег Мельник",     "grades": [6, 5, 4, 8, 7, 2, 9]},
}


def authenticate(login: str, password: str):
    """Повертає дані користувача, якщо логін і пароль правильні, інакше None."""
    user = USERS.get(login)
    if user and user["password"] == hash_password(password):
        return user
    return None


def count_grades(grades: list):
    """Повертає кількість задовільних (5–12) та незадовільних (1–4) оцінок."""
    good = sum(1 for g in grades if g in SATISFACTORY)
    bad = sum(1 for g in grades if g in UNSATISFACTORY)
    return good, bad


def show_report(user: dict) -> None:
    grades = user["grades"]
    good, bad = count_grades(grades)
    print(f"\nВітаємо, {user['name']}!")
    print("Ваші оцінки:", ", ".join(map(str, grades)))
    print(f"Задовільних (5–12): {good}")
    print(f"Незадовільних (1–4): {bad}")


def main() -> None:
    print("=== Електронний щоденник ===")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        login = input("Логін: ").strip()
        password = getpass("Пароль: ")
        user = authenticate(login, password)
        if user:
            show_report(user)
            return
        left = MAX_ATTEMPTS - attempt
        if left:
            print(f"Невірний логін або пароль. Залишилось спроб: {left}\n")
    print("Доступ заблоковано: перевищено кількість спроб.")


if __name__ == "__main__":
    main()
