# # задание 1
# class Circle:
#     def __init__(self, r):
#         self._r = r
#         self.__D = self._r * 2
#         self.__area = self._r * 2 * 3.14

#     def get_r(self):
#         return self._r
#     def get_D(self):
#         return self.__D
#     def get_area(self):
#         return self.__area

#     def set_r(self, new_r):
#         self._r = new_r
#         self.__D = self._r * 2
#         self.__area = self._r * 2 * 3.14

# cir1 = Circle(5)

# print(cir1.get_r())
# print(cir1.get_D())
# print(cir1.get_area())

# cir1.set_r(124)

# print(cir1.get_r())
# print(cir1.get_D())
# print(cir1.get_area())

# #задание 2
# class BankAccount:

#     def __init__(self, balance = 0):
#         self._balance = balance
    
#     @property
#     def balance(self):
#         return self._balance
    
#     def deposit(self, amount):
#         if not isinstance(amount, int) or amount <= 0:
#             raise ValueError("Число должно быть положительным.")
#         self._balance += amount
    
#     def withdraw(self, amount):
#         if not isinstance(amount, int) or amount <= 0:
#             raise ValueError("Число должно быть положительным.")
#         if self._balance < amount:
#             raise ValueError("На счете недостаточно средст.")
#         self._balance -= amount
    
#     def transfer(self, account, amount):
#         if not isinstance(account, BankAccount):
#             raise TypeError("Нужно значение другого аккаунта.")
#         if self._balance < amount:
#             raise ValueError("На счете недостаточно средст.")
#         self._balance -= amount
#         account.deposit(amount)



# account_a = BankAccount()
# account_a.deposit(100)

# print(f"Баланс счета A после депозита: {account_a.balance}")

# account_b = BankAccount()
# transferred_amount = min(account_a.balance, 50)
# account_a.transfer(account_b, transferred_amount)

# print(f"Переведено со счета A на счет B: {transferred_amount}")
# print(f"Остаток на счете A после перевода: {account_a.balance}")

# account_a.deposit(account_b.balance)

# print(f"Баланс счета A после добавления остатка: {account_a.balance}")

# задание 3

class User:
    def __init__(self, name, age,):
        self.name = name
        self.age = age

    def _get_name(self):
        return self.name

    def _set_name(self, new_name):
        if not isinstance(new_name, str):
            raise TypeError('Имя должно быть строкой')
        self.name = new_name

    def _get_age(self):
        return self.age

    def _set_age(self, new_age):
        if not isinstance(new_age, int):
            raise TypeError('Возраст должен быть целым числом')
        elif new_age < 0 or new_age > 110:
            raise ValueError('Возраст должен быть в пределах от 0 до 110 лет')
        self.age = new_age

    def get_name(self):
        return self._get_name()

    def set_name(self, new_name):
        self._set_name(new_name)

    def get_age(self):
        return self._get_age()

    def set_age(self, new_age):
        self._set_age(new_age)


user1 = User('Иван', 30)
print(user1.get_name())
user1.set_name('Петр')
user1.set_age(29)
print(user1.get_age())