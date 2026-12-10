from colorama_text import color_text
from dateutil_diff import date_diff
from hash_text import sha256_hash
from json_pack import to_json
from markdown_html import md_to_html
from math_circle import circle_area
from matplotlib_chart import make_chart
from numpy_stats import numpy_stats
from os_path import file_info
from pandas_summary import pandas_summary
from pillow_image import make_image
from psutil_info import system_info
from random_pick import random_pick
from tabulate_table import make_table
from yaml_dump import to_yaml


def main():
    grades = [12, 10, 8, 5, 11, 7]
    sales = [
        {"city": "Київ", "sales": 120},
        {"city": "Львів", "sales": 80},
        {"city": "Київ", "sales": 60},
        {"city": "Одеса", "sales": 95},
    ]

    print("--- Сторонні бібліотеки ---")
    print("1. numpy:", numpy_stats(grades))
    print("2. pandas:\n", pandas_summary(sales).to_string(), sep="")
    print("3. matplotlib (розмір графіка):", make_chart(grades))
    print("4. pillow (розмір, піксель):", make_image("navy"))
    print("5. colorama:", color_text("Зелений текст"))
    print("6. tabulate:\n", make_table([["Іван", 19], ["Олена", 20]]), sep="")
    print("7. pyyaml:\n", to_yaml({"user": "ivan", "grades": grades}), sep="")
    print("8. dateutil:", date_diff("2026-09-01", "2026-12-10"))
    print("9. markdown:", md_to_html("# Привіт\n**Жирний** текст"))
    print("10. psutil:", system_info())

    print("\n--- Вбудовані бібліотеки ---")
    print("11. random:", random_pick(["Яблуко", "Груша", "Банан"]))
    print("12. math (площа кола, r=5):", circle_area(5))
    print("13. json:\n", to_json({"name": "Іван", "grades": grades}), sep="")
    print("14. hashlib:", sha256_hash("hello"))
    print("15. os:", file_info("lab4/report.pdf"))


if __name__ == "__main__":
    main()
