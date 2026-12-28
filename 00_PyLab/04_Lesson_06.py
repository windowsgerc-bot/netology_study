# Программа падает на пустом списке. Добавь проверку перед обращением по индексу.
# results = []
# print(results[0])
#
# results = []
# if results != []:
#     print(results[0])
from idlelib.editor import keynames

# scores = [10, "9", 8]
# print(sorted(int(score) for score in scores))

# words = ["кот", "дом", "компьютер", "я"]
# print(sorted(words, key=len))  # сортировка по длине слова


players = [{"name": "Мия", "score": 10}, {"name": "Тимур", "score": 25}, {"name": "Аня", "score": 15}]
# print([player["name"] for player in sorted(players, key=lambda k: k["score"], reverse=True)][0])
print(max(players, key=lambda k: k["score"])["name"])
