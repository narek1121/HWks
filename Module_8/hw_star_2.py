import re


def is_date(s):
    # тут проверяем только формат
    return re.fullmatch(r"[0-9]{2}-[0-9]{2}-[0-9]{4}", s) is not None


print(is_date("15-11-2026"))
