# Отчет по продажам
from stringprep import b1_set

counts = {}

if counts:
    best = max(counts, key=counts.get)
    print(best)


# Задание 10 из 11:
# Дан список sales с полями product и amount. Посчитай в словаре через метод get,
# сколько раз продавался каждый товар, и выведи словарь количествТребования к решению:
# Используй counts[product] = counts.get(product, 0) + 1 внутри цикла
# Ожидаемый вывод (без дополнительных сообщений): {'кофе': 2, 'чай': 1}

sales = [
    {"product": "кофе", "amount": 199},
    {"product": "чай", "amount": 149},
    {"product": "кофе", "amount": 199},
]
# Сколько раз продан каждый товар
for sale in sales:
    counts[sale["product"]] = counts.get(sale["product"], 0) + 1

print(counts)

