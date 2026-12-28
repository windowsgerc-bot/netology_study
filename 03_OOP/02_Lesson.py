# Инкапсуляция - скрытие данных и методов внутри класса,
# чтобы предотвратить прямой доступ к ним из вне.
# В Python инкапсуляция достигается с помощью соглашений
# об именовании и использования свойств (property).
from threading import activeCount
from urllib import robotparser


# class Account:
#     def __init__(self, owner, balance):
#         self._owner = owner #protected
#         self.__balance = balance #private
#
#     @property
#     def balance(self):
#         return self.__balance
#
#     @property   #Свойство "Getter" - чтение
#     def owner(self):
#         return self._owner
#
#     @owner.setter #Свойство "Setter" - запись
#     def owner(self, new_owner):
#         if isinstance(new_owner, str) and len(new_owner) > 2:
#             self._owner = new_owner
#             print(f'Имя владельца изменено на: {self._owner}')
#         else:
#             raise ValueError('Имя владельца должно быть строкой и содержать более 2 символов.')
#
#     def pay(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#             print(f'Успешное списание: {amount}. Остаток на счете: {self.__balance}')
#             return True
#         else:
#             print(f'Недостаточно средств. Сумма списания: {amount}. Остаток на счете: {self.__balance}')
#             return False
#
#     def deposit(self, amount):
#         self.__balance += amount
#         print(f'Успешное пополнение: {amount}. Остаток на счете: {self.__balance}')
#         return True
#
#     def show_balance(self):
#         print(f'Текущий баланс: {self.__balance}')


# account = Account("Dmitry", 100_000)
# print(f'Владелец счета: {account.owner}')
# account.show_balance()
# account.deposit(50_000)
# account.owner = 'Lisa'
# print(account.balance)

# Наследование - это механизм, позволяющий
# создавать новый класс на основе существующего класса.


# Про роботов

# class Robot:
#     def __init__(self, name):
#         self.name = name
#         self.x = 0
#         self.y = 0
#
#     def up(self):
#         self.y += 1
#         print(f'{self.name} движется вверх')
#
#     def down(self):
#         self.y -= 1
#         print(f'{self.name} движется вниз')
#
#     def left(self):
#         self.x -= 1
#         print(f'{self.name} движется влево')
#
#     def right(self):
#         self.x += 1
#         print(f'{self.name} движется вправо')
#
#     def show_info(self):
#         print(f'Имя робота: {self.name}, координаты: ({self.x}, {self.y})')
#
#
# class SmartRobot(Robot):
#     def __init__(self, name):
#         super().__init__(name)
#         self.steps = 0
#         self.battery = 100
#
#     def up(self):
#         super().up()
#         self.steps += 1
#         self.battery -= 1
#
#     def down(self):
#         super().down()
#         self.steps += 1
#         self.battery -= 1
#
#     def left(self):
#         super().left()
#         self.steps += 1
#         self.battery -= 1
#
#     def right(self):
#         super().right()
#         self.steps += 1
#         self.battery -= 1
#
#     def show_info(self):
#         print(f'Имя робота: {self.name}\nКоординаты: ({self.x}, {self.y})\nШаги: {self.steps}\nЗаряд батареи: {self.battery}')
#
# robot = SmartRobot("Robocop")
# robot.up()
# robot.up()
# robot.right()
# robot.show_info()


# class Account:
#     def __init__(self, owner, balance):
#         self._owner = owner #protected
#         self._balance = balance #protected
#
#     def pay(self, amount):
#         if amount <= self._balance:
#             self._balance -= amount
#             print(f'Успешное списание: {amount}. Остаток на счете: {self.__balance}')
#             return True
#         else:
#             print(f'Недостаточно средств. Сумма списания: {amount}. Остаток на счете: {self._balance}')
#             return False
#
#     def deposit(self, amount):
#         self._balance += amount
#         print(f'Успешное пополнение: {amount}. Остаток на счете: {self._balance}')
#         return True
#
#
# class CreditAccount(Account):
#     def __init__(self, owner, balance, credit_limit):
#         super().__init__(owner, balance)
#         self.credit_limit = -credit_limit
#
#     def pay(self, amount):
#         if isinstance(amount, int) \
#                 and amount > 0 \
#                 and self._balance - amount >= self.credit_limit:
#             self._balance -= amount
#             return True
#         else:
#             return False
#
# account = CreditAccount("Dmitry", 0, 50_000)
# print(account._balance)
# print(account.credit_limit)
# account.pay(200_000)
# # account.deposit(50_000)
# print(account._balance)

# class User:
#     def __init__(self, name, phone):
#         self.name = name
#         self.phone = phone
#
#     def show(self):
#         print(f'Имя: {self.name}, телефон: {self.phone}')
#
#
# class Friend(User):
#     def show(self):
#         print(f'Мой друг {self.name}, его телефон: {self.phone}')
#
#
# class Spider:
#     def show(self):
#         print('Я паук')
#
#     def show_new(self):
#         print(f'Я паук, я могу плести паутину')
#
# class SpiderMan(Spider, Friend):
#     def show_new(self):
#         print(f'Я человек-паук, я могу плести паутину и у меня есть друг {self.name}')
#
#     def help(self):
#         print(f'Я помогаю людям')
#
# user_01 = User('Dmitry', 9175019279)
# user_01.show()
# friend_01 = Friend('Lisa', 9169111444)
# friend_01.show()
#
# tarantul = Spider()
# tarantul.show()
# tarantul.show_new()
#
# spiderman = SpiderMan('Peter Parker', 9175019279)
# spiderman.show()
# spiderman.show_new()
# spiderman.help()
#
# print(SpiderMan.mro())

# Полиморфизм - это способность объектов разных классов реагировать
# на одинаковые сообщения (методы) по-разному.

# print(0.1 + 0.2)

# class Price:
#     def __init__(self, rub, kop):
#         self.rub = rub
#         self.kop = kop
#
#     def _total(self):
#         return self.rub * 100 + self.kop
#
#     def __add__(self, other):
#         total = self._total() + other._total()
#         rub = total // 100
#         kop = total % 100
#         return Price(rub, kop)
#
#     def __sub__(self, other):
#         total = self._total() - other._total()
#         rub = total // 100
#         kop = total % 100
#         return Price(rub, kop)
#
#     def __mul__(self, multiplier):
#         if isinstance(multiplier, int):
#             total = self._total() * multiplier
#             rub = total // 100
#             kop = total % 100
#             return Price(rub, kop)
#         else:
#             raise TypeError("Multiplier must be an integer")
#
#     def __rmul__(self, multiplier):
#         if isinstance(multiplier, int):
#             total = self._total() * multiplier
#             rub = total // 100
#             kop = total % 100
#             return Price(rub, kop)
#         else:
#             raise TypeError("Multiplier must be an integer")
#
#     def __iadd__(self, other):
#         total = self._total() + other._total()
#         self.rub = total // 100
#         self.kop = total % 100
#         return self
#
#     def __eq__(self, other):
#         return self._total() == other._total()
#
#     def __gt__(self, other):
#         return self._total() > other._total()
#
#     def __ge__(self, other):
#         return self._total() >= other._total()
#
#     def __lt__(self, other):
#         return self._total() < other._total()
#
#     def __str__(self):
#         return f"{self.rub} рублей {self.kop} копеек"
#
#     def __repr__(self):
#         return f"{self.rub} рублей {self.kop} копеек"
#
# price_01 = Price(15_555, 50)
# price_02 = Price(15_555, 50)
# price_03 = Price(10_000, 00)
#
# #
# # def str(obj):
# #     return obj.__str__()
#
# prices = [price_01, price_02, price_03]
#
# print("; ".join(str(price) for price in prices))
# print(price_03 + price_02)
# print(price_01 + price_03)
#
# print(price_02 - price_03)
# print(price_02 * 2)
#
# # lst = [1, 2]
# # print(id(lst))
# # lst.extend([3])
# # print(id(lst))
#
#
# # print(price_01)
# # print(id(price_01))
# # price_01 += price_02
# # print(price_01)
# # print(id(price_01))
#
#
# print(price_01 == price_02)
# print(price_01 != price_03)
# print(price_01 < price_02)


class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

animals = [Dog(), Cat()]
for f in animals:
    print(f.speak())