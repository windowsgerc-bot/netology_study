# 10 из 11
words = ["дом", "кот", "игра", "стол"]
# Ключ - последний символ
words = sorted(words, key=lambda x: x[-1])
print(words)

# 11 из 11
players = [("Мия", 10), ("Тимур", 25), ("Аня", 15)]
# По очкам, по убыванию
players = sorted(players, key=lambda x: x[1], reverse=True)
print(players)