# Импорты
import random


# Класс для тестирования игры
class Hero:
    def __init__(self, name, hp, mp, armor, attack_min, attack_max, dodge_chance, crit_chance, potions, skill_name):
        self.name = name
        self.hp = hp
        self.mp = mp
        self.armor = armor
        self.attack_min = attack_min
        self.attack_max = attack_max
        self.dodge_chance = dodge_chance
        self.crit_chance = crit_chance
        self.potions = potions
        self.skill_name = skill_name
        self.max_hp = self.hp
        self.cooldown = 0

    def attack(self, target):
        damage = random.randint(self.attack_min, self.attack_max)
        is_critical = random.random() < self.crit_chance
        if is_critical:
            damage *= 2
            print(f'💥 {self.name}: критический удар!')
        target.take_damage(damage)

    def take_damage(self, damage):
        if random.random() < self.dodge_chance:
            print(f'💨 {self.name} уклонился!')
            return
        actual_damage = max(damage - self.armor, 0)
        self.hp = max(0, self.hp - actual_damage)
        print(f'{self.name} получил {actual_damage} урона. HP: {self.hp}/{self.max_hp}')

# В классе Hero:
    def use_skill(self, target):
        if self.cooldown > 0:
            print(f'{self.name}: способность перезаряжается ({self.cooldown} ход.)')
            return
        if self.mp < 10:
            print(f'{self.name}: не хватает маны!')
            return
        self.mp -= 10
        self.cooldown = 3
        damage = random.randint(self.attack_min, self.attack_max) * 2
        print(f'✨ {self.name} использует «{self.skill_name}»!')
        target.take_damage(damage)

    def use_potion(self):
        if self.potions <= 0:
            print(f'{self.name}: зелья закончились!')
            return
        if self.hp == self.max_hp:
            print(f'{self.name}: здоровье уже полное!')
            return
        self.potions -= 1
        healed = min(self.max_hp, self.hp + 30) - self.hp
        self.hp += healed
        print(f'🧪 {self.name} выпил зелье и восстановил {healed} HP. Осталось: {self.potions}')

class Monster:
    def __init__(self, name, hp, armor, attack_min, attack_max, dodge_chance, crit_chance, skill_name):
        self.name = name
        self.hp = hp
        self.armor = armor
        self.attack_min = attack_min
        self.attack_max = attack_max
        self.dodge_chance = dodge_chance
        self.crit_chance = crit_chance
        self.skill_name = skill_name
        self.max_hp = self.hp

    def attack(self, target):
        damage = random.randint(self.attack_min, self.attack_max)
        is_critical = random.random() < self.crit_chance
        if is_critical:
            damage *= 2
            print(f'💥 {self.name}: критический удар!')
        target.take_damage(damage)

    def take_damage(self, damage):
        if random.random() < self.dodge_chance:
            print(f'💨 {self.name} уклонился!')
            return
        actual_damage = max(damage - self.armor, 0)
        self.hp = max(0, self.hp - actual_damage)
        print(f'{self.name} получил {actual_damage} урона. HP: {self.hp}/{self.max_hp}')

warrior = Hero(
    name='Воин',
    hp=100,
    mp=50,
    armor=10,
    attack_min=10,
    attack_max=20,
    dodge_chance=0.1,
    crit_chance=0.2,
    potions=3,
    skill_name='Мощный удар'
)

monster = Monster(
    name='Гоблин',
    hp=80,
    armor=5,
    attack_min=5,
    attack_max=15,
    dodge_chance=0.05,
    crit_chance=0.1,
    skill_name='Ярость'
)

# Бой:
while warrior.hp > 0 and monster.hp > 0:
    if warrior.cooldown > 0:
        warrior.cooldown -= 1

    warrior.use_skill(monster)
    if monster.hp <= 0:
        break
    monster.attack(warrior)

print('Бой окончен!')


print(f'Объект: {warrior.name}, HP: {warrior.hp}/{warrior.max_hp}, Броня: {warrior.armor}')
print(f'Объект: {monster.name}, HP: {monster.hp}/{monster.max_hp}, Броня: {monster.armor}')

warrior.attack(monster)
monster.attack(warrior)