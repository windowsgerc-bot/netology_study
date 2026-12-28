# Правильная конструкция функции с изменяемым аргументом по умолчанию

def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart

first = add_item("хлеб")
second = add_item("молоко")

print(first)
print(second)

# 10 из 10
def new_team(captain, members=None):
    if members is None:
        members = []
    members.append(captain)
    return members


print(new_team("Мия"))
print(new_team("Тимур"))





# 11 из 11