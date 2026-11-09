# 10 из 11
def ticket(age):
    if age >= 65:
        return "пенсионер"
    elif age >= 18:
        return "взрослый"
    elif age >= 7:
        return "школьник"
    return "дошкольник"

print(ticket(17))

print("-" * 20)



# 11 из 11
words = ["кот", "дом", "компьютер", "стол"]
# Первое длинное слово
for word in words:
    if len(word) > 5:
        print(word)
        break
else:
    print("нет")


