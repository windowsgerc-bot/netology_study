# 10 из 11
values = [10, -3, 25, -8, 7]
total = 0
positive = 0
# Два накопителя, один цикл
for value in values:
    total += value
    if value > 0:
        positive += 1
print(total, positive)

print("-" * 20)

# 11 из 11
words = ["кот", "компьютер", "дом"]
longest = None
for word in words:
    if longest is None or len(word) > len(longest):
        longest = word
print(longest)