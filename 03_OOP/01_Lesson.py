# class Robot:
#     name = "Робот"
#     energy = 100
#
#     def move(self):
#         self.energy -= 5
#         print(f'Робот {self.name} двигается')
#
# robot_1 = Robot()
# robot_2 = Robot()
#
# robot_1.name = 'Электроник'
#
# print(robot_1.name)
# print(robot_2.name)
#
#
# # print(Robot.__dict__)
#
# robot_1.move()
# Robot.move(robot_1)
# print(robot_1.energy)
# print(robot_2.energy)
#
# print(robot_1.__dict__)
# print(robot_2.__dict__)

# class Robot:
#     def __init__(self, name):
#         self.name = name
#         self.energy = 100
#
#     def move(self):
#         self.energy -= 5
#         print(f'Робот {self.name} двигается')
#
# robot_1 = Robot('Электроник')
# robot_2 = Robot('Терминатор')
#
# print(robot_1.__dict__)
# print(robot_2.__dict__)


# class ForeignPassport:
#     def __init__(self, name):
#         self.name = name
#         self.visas = []
#
#
#     def add_visa(self, country):
#         self.visas.append(country)
#
#     def show_visas(self):
#         print(f'{self.name} has visa:'
#               f' {", ".join(self.visas)}')
#
#
# passport = ForeignPassport('Timur')
# passport_2 = ForeignPassport('Dima')
# passport.add_visa('China')
# passport.add_visa('USA')
# passport.show_visas()
# passport_2.show_visas()

from datetime import datetime
from logging import setLogRecordFactory
from threading import activeCount


#
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
#
# class Client:
#     def __init__(self, name, reg_year, orders: int = 0, is_employee: bool = False):
#         self.is_employee = is_employee
#         self.name = name
#         self.reg_year = reg_year
#         self.orders = orders
#
#     def make_order(self, product, amount):
#         discount = self.calc_discount()
#         full_price = product.price * amount
#         discount_price = full_price * (1 - discount)
#         print(f'Покупатель {self.name} сделал заказ на {product.name} '
#               f'в количестве {amount}.\n'
#               f'Полная цена: {full_price} рублей\n'
#               f'Скидка: {discount * 100:g}%\n'
#               f'Цена со скидкой: {discount_price:g} рублей')
#         self.orders += 1
#
#     def calc_discount(self):
#         discount = datetime.now().year - self.reg_year
#         discount += (self.orders // 10) * 2
#         if discount > 20:
#             discount = 20
#         if self.is_employee:
#             discount += 10
#         return discount /100
#
#
# apple = Product("Apple", 100)
# bread = Product("Bread", 150)
#
# client = Client('Тимур', 2020, 100, is_employee=True)
#
# client.make_order(apple, 10)
# print(client.orders)


class Account:
    def __init__(self, balance: int=0):
        self.balance = balance

    def pay(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        else:
            return False

    def add(self, amount):
        self.balance += amount
        return True

class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}

    def create_account(self, owner, balance):
        account = self.accounts.get(owner)
        if account:
            print(f'У Вас уже есть счёт в банке')
        else:
            self.accounts[owner] = Account(balance)
            print(f'Счёт создан')

    def deposite(self, owner, amount):
        account = self.accounts.get(owner)
        if account:
            result = account.add(amount)
            print(f'Успешно' if result else 'Не успешно')
        else:
            print('У Вас еще нет счета в банке')

    def withdraw(self, owner, amount):
        account = self.accounts.get(owner)
        if account:
            result = account.pay(amount)
            print(f'Успешно' if result else 'Не успешно')
        else:
            print('У Вас еще нет счета в банке')

    def show_accounts(self):
        print(f'Список счетов банка {self.name}:')
        for i, (owner, account) in enumerate(self.accounts.items(), start=1):
            print(f'{i}: {owner} - {account.balance}')

bank = Bank('Gamma-Bank')
bank.create_account('Dima', 0)
bank.deposite('Dima', 10_000)
bank.withdraw('Dima', 9_000)
bank.show_accounts()

