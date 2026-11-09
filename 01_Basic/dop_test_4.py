import random

# Словарь с характеристиками героя
hero = {
    "name": "Рыцарь",
    "hp": 100,
    "attack": 15,
    "armor": 5,
    "potions": 3  # Количество зелий в инвентаре (список не нужен, достаточно счетчика)
}

# Словарь с характеристиками монстра
monster = {
    "name": "Дракон",
    "hp": 120,
    "attack": 20
}

max_hp = hero["hp"]
is_defending = False

while hero['hp'] > 0 and monster['hp'] > 0:
    action = input(f'🗡️: {hero["name"]} - {hero["hp"]} \n👿: {monster["name"]} - {monster["hp"]} \n{"-"*20} \n Действия: \n 1. Атаковать \n 2. Выпить зелье \n 3. Защита \nВведите выбор: ')
    match action:
        case "1":
            damage = random.randint(5, hero["attack"])
            if random.random() < 0.1:
                monster["hp"] -= damage * 2
                print(f'{"-" * 20} \n💥 Вы нанесли критический удар. {damage * 2} урона')
            else:
                monster["hp"] -= damage
                print(f'{"-"*20} \nВы нанесли {damage} урона')
        case "2":
            if hero["potions"] > 0:
                hero["potions"] -= 1
                hp_add = random.randint(5, 50)
                print(f'{"-"*20} \nВаше здоровье пополнено на {hp_add} единиц\nОсталось: {hero["potions"]} зелий\n{"-"*20} ')
                hero["hp"] += hp_add
                if hero["hp"] > max_hp:
                    hero["hp"] = max_hp
            else:
                print("У Вас закончились зелья. Пропуск хода")
        case "3":
            is_defending = True
            print(f'{"-" * 20} \n🛡️ Вы встали в защиту! Ваша броня утроена на этот ход.\n{"-" * 20}')
        case _:
            print("Вы ошиблись с выбором. Пропуск хода")

    if monster["hp"] > 0:
        current_armor = hero["armor"] * 3 if is_defending else hero["armor"]
        hp_minus = max(1, random.randint(5, monster["attack"]) - current_armor)
        if hp_minus > 1:
            hero["hp"] -= hp_minus
            print(f'{"-" * 20} \nМонстр нанес {hp_minus} урона \n{"-" * 20}')
            is_defending = False
        else:
            print(f'Отличная защита. Монстр нанес {hp_minus} урона \n{"-" * 20}')
            hero["hp"] -= hp_minus
            is_defending = False
    else:
        break

if hero["hp"] <= 0:
    print(f'{"-" * 20} \nК сожалению, ты проиграл! Дракон оказался сильнее (((\n{"-" * 20}')
else:
    print(f'{"-" * 20} \nПоздравляю! Ты победил дракона!\n{"-" * 20}')




