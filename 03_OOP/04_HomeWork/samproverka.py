# Задача 1,2:
from dataclasses import dataclass
from hashlib import file_digest
from os import read


# def is_closed(file_):
#     if file_.closed:
#         return f'закрыт'
#     else:
#         return f'открыт'
#
# def read_recipes(file_path):
#     with open(file_path, 'r', encoding='utf-8') as f:
#         lines = [line.strip() for line in f if line.strip() != '']
#     print(f'Информация о файле: {f}')
#     print(f'Содержимое файла:\n{lines}')
#
#     cook_book = {}
#     i = 0
#     while i < len(lines):
#         dish_name = lines[i]
#         num_ing = int(lines[i + 1])
#         ing = []
#         for k in range(num_ing):
#             ing_name, ing_num, ing_unit = lines[i + 2 + k].split(' | ')
#             ing.append({'ingredient_name': ing_name, 'quantity': int(ing_num), 'measure': ing_unit})
#         cook_book[dish_name] = ing
#         i += 2 + num_ing
#
#     print(f'Состояние файла: {is_closed(f)}')
#     return cook_book
#
# cook_book = read_recipes('recipes.txt')
# print(f'Итоговый словарь:\n{cook_book}')
#
# def get_shop_list_by_dishes(cook_book: dict, dishes: list, person_count: int) -> dict:
#     print(f'Список блюд для гостей: {dishes}')
#     shop_list = {}
#     for dish in dishes:
#         for ingredient in cook_book.get(dish, []):
#             ing_name = ingredient['ingredient_name']
#             ing_quantity = ingredient['quantity'] * person_count
#             ing_unit = ingredient['measure']
#
#             if ing_name in shop_list:
#                 shop_list[ing_name]['quantity'] += ing_quantity
#             else:
#                 shop_list[ing_name] = {'measure': ing_unit, 'quantity': ing_quantity}
#
#     print('Количество гостей:', person_count)
#     return shop_list
#
# dishes = ['Утка по-пекински', 'Запеченный картофель']
# print(get_shop_list_by_dishes(cook_book, dishes, 4))


# Задача 3:



def is_closed(file_):
    if file_.closed:
        return f'закрыт'
    else:
        return f'открыт'

def make_total(files, output):
    data = []

    for file in files:
        with open(file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        data.append((file, len(lines), lines))

    data.sort(key=lambda x: x[1])

    with open(output, 'w', encoding='utf-8') as out:
        for file_name, line_count, lines in data:
            out.write(f'Название файла: {file_name}\n')
            out.write(f'Количество строк: {line_count}\n')
            for idx, line in enumerate(lines, start=1):
                out.write(f'Строка {idx}: {line.strip()} | Файл: {file_name}\n')

    return print(data)

input_files_list = ['1.txt', '2.txt', '3.txt']
output = 'output.txt'

make_total(input_files_list, output)