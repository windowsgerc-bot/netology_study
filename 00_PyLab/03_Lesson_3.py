# def split_name(full:str) -> tuple[str, str]:
#     first, last = full.split()
#     return first, last
#
#
# print("-".join(split_name("Мия Соколова")))

raw_data = [
    "Иван 85",
    "Анна 92",
    "Петр 45",
    "Мария 78",
    "Олег 59",
    "Елена 100"
]

# Напиши функцию parse_data(data: list[str]) -> list[tuple[str, int]].
# Она должна:
# Создать пустой список.
# Пройти циклом for по каждой строке.
# Разбить строку через .split() (получится список из двух элементов: имя и балл).
# Превратить балл из строки в число (int).
# Добавить в новый список кортеж из имени и числа.
# Вернуть этот новый список.

def parse_data(data: list[str]) -> list[tuple[str, int]]:
    parsed_data = []
    for n in data:
        name, score = n.split()
        parsed_data.append((name, int(score)))
    return to_dict(parsed_data)


# Шаг 2: Превращение в Словарь
# Напиши функцию to_dict(parsed_data: list[tuple[str, int]]) -> dict[str, int].
# Она должна:
# Принять список кортежей из Шага 1.
# Создать пустой словарь.
# Пройти циклом по кортежам и добавить их в словарь, где ключ — это имя, а значение — балл.
# Вернуть словарь.


def to_dict(parsed_data: list[tuple[str, int]]) -> dict[str, int]:
    student_dict = {}
    for name, score in parsed_data:
        student_dict[name] = score
    return get_stats(student_dict)


# Шаг 3: Аналитика (Математика)
# Напиши функцию get_stats(students: dict[str, int]).
# Она должна принимать словарь студентов и возвращать кортеж из трех значений:
# Средний балл (сумма всех баллов, деленная на количество студентов). Округли до 1 знака после запятой.
# Имя лучшего студента (у кого максимальный балл).
# Количество двоечников (тех, у кого балл меньше 60).
# Подсказка: Чтобы найти лучшего, используй max(students, key=students.get). Чтобы посчитать сумму, используй sum(students.values()), а количество — len(students).

def get_stats(students: dict[str, int]) -> tuple[float, str, int]:
    average_score = round(sum(students.values()) / len(students), 1)
    best_student = max(students, key=students.get)
    failing_students_count = sum(1 for score in students.values() if score < 60)
    return average_score, best_student, failing_students_count


# Шаг 4: Красивый вывод
# Напиши код (вне функций), который:
# Вызывает функции по цепочке.
# Распаковывает результат из Шага 3 в переменные average, best_student, losers.
# Выводит красивый отчет с помощью f-строк (и метода :.1f для среднего балла):

print(
    f'{"-" * 10} Отчёт по группке {"-" * 10}\n',
    f'Средний балл: {parse_data(raw_data)[0]:.1f}\n',
    f'Лучший студент: {parse_data(raw_data)[1]}\n',
    f'Количество двоечников: {parse_data(raw_data)[2]}\n',
    f'{"-" * 35}'
    )

