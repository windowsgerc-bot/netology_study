# 10 из 11
names = ["Аня", "Тимур", "Мия"]
scores = [10, 8, 6]
# Место, имя, очки

for place, (name, score) in enumerate(zip(names, scores), 1):
    print(f"{place}. {name} - {score}")

print("-" * 20)

# 11 из 11
names = ["Аня", "Тимур", "Мия", "Олег"]
scores = [9, 6, 8, 5]

best = [name for name, score in zip(names, scores) if score > 7]

print(", ".join(best))