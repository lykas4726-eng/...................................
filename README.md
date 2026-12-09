# Невбудовані бібліотеки:
import requests
import numpy as np
import pandas as pd
from colorama import Fore, init
import pyfiglet
from faker import Faker
import emoji
import qrcode
from rich import print as rprint
import pyjokes

# Вбудовані бібліотеки:
import math
import random
import datetime
import os
import statistics

init(autoreset=True)


def requests_example():
    print("\n1. requests")
    response = requests.get("https://www.google.com")
    print("Status code:", response.status_code)


def numpy_example():
    print("\n2. numpy")
    arr = np.array([1, 2, 3, 4, 5])
    print(arr * 2)


def pandas_example():
    print("\n3. pandas")
    df = pd.DataFrame({
        "Ім'я": ["Іван", "Петро"],
        "Вік": [18, 19]
    })
    print(df)


def colorama_example():
    print("\n4. colorama")
    print(Fore.GREEN + "Зелений текст")


def pyfiglet_example():
    print("\n5. pyfiglet")
    print(pyfiglet.figlet_format("LAB4"))


def faker_example():
    print("\n6. faker")
    fake = Faker()
    print("Випадкове ім'я:", fake.name())


def emoji_example():
    print("\n7. emoji")
    print(emoji.emojize(":thumbs_up:"))


def qrcode_example():
    print("\n8. qrcode")
    img = qrcode.make("Hello World")
    img.save("qr.png")
    print("QR-код збережено у файл qr.png")


def rich_example():
    print("\n9. rich")
    rprint("[bold blue]Привіт від Rich![/bold blue]")


def pyjokes_example():
    print("\n10. pyjokes")
    print(pyjokes.get_joke())


def math_example():
    print("\n11. math")
    print("Корінь з 144 =", math.sqrt(144))


def random_example():
    print("\n12. random")
    print("Випадкове число:", random.randint(1, 100))


def datetime_example():
    print("\n13. datetime")
    print("Поточна дата:", datetime.datetime.now())


def os_example():
    print("\n14. os")
    print("Поточна директорія:", os.getcwd())


def statistics_example():
    print("\n15. statistics")
    nums = [5, 10, 15, 20]
    print("Середнє значення:", statistics.mean(nums))


def main():
    requests_example()
    numpy_example()
    pandas_example()
    colorama_example()
    pyfiglet_example()
    faker_example()
    emoji_example()
    qrcode_example()
    rich_example()
    pyjokes_example()

    math_example()
    random_example()
    datetime_example()
    os_example()
    statistics_example()


if name == "main":
    main()
