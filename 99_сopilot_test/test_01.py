import random


HERO_CLASSES = {
    "1": {
        "name": "Воин",
        "hp": 140,
        "attack_min": 12,
        "attack_max": 20,
        "armor": 8,
        "dodge_chance": 0.08,
        "crit_chance": 0.10,
        "potions": 3,
        "skill_name": "Сокрушительный удар",
        "skill_type": "heavy_strike",
    },
    "2": {
        "name": "Лучник",
        "hp": 105,
        "attack_min": 10,
        "attack_max": 18,
        "armor": 3,
        "dodge_chance": 0.25,
        "crit_chance": 0.20,
        "potions": 3,
        "skill_name": "Залп из трёх стрел",
        "skill_type": "volley",
    },
    "3": {
        "name": "Маг",
        "hp": 90,
        "attack_min": 14,
        "attack_max": 22,
        "armor": 2,
        "dodge_chance": 0.12,
        "crit_chance": 0.12,
        "potions": 3,
        "skill_name": "Огненный шар",
        "skill_type": "fireball",
    },
}

MONSTER = {
    "name": "Дракон",
    "hp": 150,
    "max_hp": 150,
    "attack_min": 10,
    "attack_max": 20,
}


def choose_hero():
    print("=" * 40)
    print("Выберите героя:")
    print("1. Воин — много здоровья и крепкая броня")
    print("2. Лучник — ловкий и чаще наносит критические удары")
    print("3. Маг — слабая защита, но мощная магическая атака")
    print("=" * 40)

    while True:
        choice = input("Ваш выбор: ").strip()
        if choice in HERO_CLASSES:
            hero = HERO_CLASSES[choice].copy()
            hero["max_hp"] = hero["hp"]
            hero["skill_cooldown"] = 0
            return hero

        print("Введите 1, 2 или 3.")


def show_status(hero, monster):
    print("\n" + "-" * 40)
    print(
        f"🧙 {hero['name']}: "
        f"{hero['hp']}/{hero['max_hp']} HP | "
        f"🛡️ броня: {hero['armor']} | "
        f"💨 уклонение: {hero['dodge_chance']:.0%} | "
        f"🧪 зелий: {hero['potions']}"
    )
    print(f"🐉 {monster['name']}: {monster['hp']}/{monster['max_hp']} HP")
    print("-" * 40)


def choose_action(hero):
    while True:
        print(
            "\nВаш ход:\n"
            "1. Атаковать\n"
            "2. Выпить зелье\n"
            "3. Защищаться\n"
            f"4. Особая способность: {hero['skill_name']}"
        )
        action = input("Выберите действие: ").strip()

        if action not in {"1", "2", "3", "4"}:
            print("Такого действия нет. Попробуйте ещё раз.")
            continue

        if action == "2":
            if hero["potions"] == 0:
                print("Зелья закончились. Выберите другое действие.")
                continue
            if hero["hp"] == hero["max_hp"]:
                print("Здоровье уже полное. Приберегите зелье.")
                continue

        if action == "4" and hero["skill_cooldown"] > 0:
            print(
                f"Способность ещё перезаряжается: "
                f"{hero['skill_cooldown']} ход(а)."
            )
            continue

        return action


def attack_monster(hero, monster):
    damage = random.randint(hero["attack_min"], hero["attack_max"])
    is_critical = random.random() < hero["crit_chance"]

    if is_critical:
        damage *= 2

    actual_damage = min(damage, monster["hp"])
    monster["hp"] -= actual_damage

    if is_critical:
        print(f"\n💥 Критический удар! Дракон получил {actual_damage} урона.")
    else:
        print(f"\nВы нанесли дракону {actual_damage} урона.")


def use_special_ability(hero, monster):
    skill_type = hero["skill_type"]

    if skill_type == "heavy_strike":
        damage = random.randint(hero["attack_min"], hero["attack_max"]) * 2
        actual_damage = min(damage, monster["hp"])
        monster["hp"] -= actual_damage
        print(f"\n⚔️ Сокрушительный удар! Дракон получил {actual_damage} урона.")

    elif skill_type == "volley":
        total_damage = 0
        for _ in range(3):
            if monster["hp"] - total_damage <= 0:
                break
            total_damage += random.randint(5, 10)

        actual_damage = min(total_damage, monster["hp"])
        monster["hp"] -= actual_damage
        print(f"\n🏹 Залп из трёх стрел! Дракон получил {actual_damage} урона.")

    elif skill_type == "fireball":
        damage = random.randint(28, 38)
        actual_damage = min(damage, monster["hp"])
        monster["hp"] -= actual_damage
        print(f"\n🔥 Огненный шар! Дракон получил {actual_damage} урона.")

    hero["skill_cooldown"] = 3


def use_potion(hero):
    hero["potions"] -= 1
    healing = random.randint(25, 45)
    old_hp = hero["hp"]
    hero["hp"] = min(hero["max_hp"], hero["hp"] + healing)
    restored_hp = hero["hp"] - old_hp

    print(f"\n🧪 Вы восстановили {restored_hp} HP.")
    print(f"Осталось зелий: {hero['potions']}.")


def monster_attack(hero, monster, is_defending):
    if random.random() < 0.2:
        damage = random.randint(18, 30)
        print("\n🔥 Дракон атакует огненным дыханием!")
    else:
        damage = random.randint(monster["attack_min"], monster["attack_max"])
        print("\n🐉 Дракон атакует!")

    if random.random() < hero["dodge_chance"]:
        print(f"💨 {hero['name']} уклонился от атаки!")
        return

    armor = hero["armor"] * 2 if is_defending else hero["armor"]
    damage = max(0, damage - armor)
    hero["hp"] = max(0, hero["hp"] - damage)

    if damage == 0:
        print("🛡️ Броня полностью поглотила урон.")
    else:
        print(f"Вы получили {damage} урона.")


def main():
    hero = choose_hero()
    monster = MONSTER.copy()

    print(f"\nВы выбрали героя: {hero['name']}!")
    print(f"Его особая способность: {hero['skill_name']}.")
    print(f"Шанс уклонения — {hero['dodge_chance']:.0%}.")
    print("Уклонение срабатывает автоматически во время атак дракона.")

    while hero["hp"] > 0 and monster["hp"] > 0:
        if hero["skill_cooldown"] > 0:
            hero["skill_cooldown"] -= 1

        show_status(hero, monster)
        action = choose_action(hero)
        is_defending = False

        if action == "1":
            attack_monster(hero, monster)
        elif action == "2":
            use_potion(hero)
        elif action == "3":
            is_defending = True
            print("\n🛡️ Вы приготовились защищаться. Броня усилена на этот ход.")
        elif action == "4":
            use_special_ability(hero, monster)

        if monster["hp"] > 0:
            monster_attack(hero, monster, is_defending)

    print("\n" + "=" * 40)
    if hero["hp"] <= 0:
        print("☠️ Вы проиграли. Дракон оказался сильнее.")
    else:
        print(f"🏆 Победа! {hero['name']} одолел дракона!")
    print("=" * 40)


if __name__ == "__main__":
    main()