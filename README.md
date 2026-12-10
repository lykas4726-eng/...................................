# Лабораторна робота 2: консольна міні-програма «Електронний щоденник»

USERS = {
    "ivan":   {"password": "1111", "name": "Іван Петренко",     "grades": [12, 10, 8, 11, 9, 7]},
    "olena":  {"password": "2222", "name": "Олена Коваленко",   "grades": [5, 4, 6, 3, 8, 2, 7]},
    "andrii": {"password": "3333", "name": "Андрій Шевченко",   "grades": [1, 2, 3, 4, 4, 3]},
    "maria":  {"password": "4444", "name": "Марія Бондаренко",  "grades": [12, 12, 11, 10, 12]},
    "oleh":   {"password": "5555", "name": "Олег Мельник",      "grades": [6, 5, 9, 4, 7, 10, 3]},
}

MAX_ATTEMPTS = 3


def login():
    for attempt in range(1, MAX_ATTEMPTS + 1):
        username = input("Логін: ").strip()
        password = input("Пароль: ").strip()

        user = USERS.get(username)
        if user is not None and user["password"] == password:
            return user

        left = MAX_ATTEMPTS - attempt
        if left > 0:
            print(f"Невірний логін або пароль. Залишилось спроб: {left}\n")
    return None


def show_grades(user):
    grades = user["grades"]
    satisfactory = sum(1 for g in grades if 5 <= g <= 12)
    unsatisfactory = sum(1 for g in grades if 1 <= g <= 4)

    print(f"\nВітаємо, {user['name']}!")
    print("Ваші оцінки:", ", ".join(map(str, grades)))
    print(f"Задовільних оцінок (5–12): {satisfactory}")
    print(f"Незадовільних оцінок (1–4): {unsatisfactory}")


def main():
    print("=== Електронний щоденник ===")
    user = login()
    if user is None:
        print("Забагато невдалих спроб. Доступ заблоковано.")
        return
    show_grades(user)


if name == "main":
    main()
