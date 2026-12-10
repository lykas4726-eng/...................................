import psutil


def system_info():
    return {
        "ядер процесора": psutil.cpu_count(),
        "оперативна пам'ять, ГБ": round(psutil.virtual_memory().total / 1024 ** 3, 1),
    }
