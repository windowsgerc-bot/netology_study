# from unittest import result
#
# grades = [
#     "Иван: 5",
#     "Мария: 4",
#     "Иван: 3",
#     "Петр: 5",
#     "Мария: 5",
#     "Анна: 4",
#     "Иван: 4"
# ]
#
# # Написать программу, которая создаст словарь.
# # Ключами словаря должны быть имена студентов (строки).
# # Значениями должны быть списки с оценками этого студента.
# # Вывести этот словарь на экран.
#
# # {'Иван': [5, 3, 4], 'Мария': [4, 5], 'Петр': [5], 'Анна': [4]}
# # print(grades)
#
# result = {}
#
# for item in grades:
#     print(item.split(": "))
#     parts = item.split(": ")
#     name = parts[0]
#     grade = parts[1]
#
#     if name in result:
#         result[name].append(grade)
#     else:
#         result[name] = [grade]
#
# print(result)


#-------------------------------------------------------

# text = "python это круто python это мощно python это лучший язык"
#
# # Написать программу, которая создаст словарь.
# # Ключами будут сами слова (например, 'python', 'это').
# # Значениями будут числа — сколько раз это слово встретилось в тексте.
# # Вывести словарь на экран.
#
# list_1 = text.split()
# result = {}
#
# for word in list_1:
#     if word in result:
#         result[word] += 1
#     else:
#         result[word] = 1
#
# print(result)


#-------------------------------------------------------

transactions = [
    "яблоки: +10",
    "груши: +5",
    "яблоки: -3",
    "бананы: +8",
    "груши: -7",  # Внимание: пытаемся списать больше, чем есть!
    "яблоки: +2"
]

# Написать программу, которая обработает эти транзакции
# и создаст словарь с текущими остатками товаров на складе.

result = {}

for transaction in transactions:
    parts = transaction.split(": ")

    name = parts[0]
    amount = int(parts[1])

    if name in result:
        new_balance = result[name] + amount

        if new_balance < 0:
            new_balance = 0

    else:
        result[name] = amount

print(result)
