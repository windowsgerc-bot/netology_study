# Методы словаря
# Программа падает при удалении дешёвых позиций во время обхода. Исправь, собирая новый словарь.
# prices = {"кофе": 199, "чай": 90}
# for key in prices:
#     if prices[key] < 100:
#         del prices[key]
# print(prices)

# Правильное решение:
# prices = {"кофе": 199, "чай": 90}
# prices = {key: value for key, value in prices.items() if value >= 100}
# print(prices)

inventory = {"кофе": 12, "чай": 8}
for key, value in inventory.items():
    print(f'{key}: {value}')


