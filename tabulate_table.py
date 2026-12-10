from tabulate import tabulate


def make_table(rows):
    return tabulate(rows, headers=["Ім'я", "Вік"], tablefmt="grid")
