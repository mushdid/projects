# # задание 1
# class Bachelor:
#     def __init__(self, firstName, lastName, group, averageMark):
#         self.firstName = firstName
#         self.lastName = lastName
#         self.group = group
#         self.averageMark = averageMark

#     def getScholarship(self):
#         if self.averageMark == 5:
#             return 10000
#         elif self.averageMark > 3:
#             return 5000
#         else:
#             return 0

# class Undergraduate(Bachelor):
#     def __init__(self, firstName, lastName, group, averageMark, researchWork):
#         super().__init__(firstName, lastName, group, averageMark)
#         self.researchWork = researchWork

#     def getScholarship(self):
#         if self.averageMark == 5:
#             return 15000
#         elif self.averageMark > 3:
#             return 7500
#         else:
#             return 0

# students = [
#     Bachelor("Иван", "Иванов", "Группа 101", 4.5),
#     Undergraduate("Петр", "Петров", "Группа 102", 5.0, "Исследование AI"),
#     Bachelor("Сидор", "Сидоров", "Группа 103", 3.2),
#     Undergraduate("Мария", "Кузнецова", "Группа 104", 4.8, "Исследование ML")
# ]

# for student in students:
#     scholarship = student.getScholarship()
#     print(f"{student.firstName} {student.lastName} ({student.group}): Стипендия {scholarship} р.")

# # задание 2
# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def makeNoise(self):
#         print(f"{self.name} издает звук.")

#     def eat(self):
#         print(f"{self.name} ест.")

#     def getDescription(self):
#         return f"Это животное по имени {self.name}."

# class Dog(Animal):
#     def makeNoise(self):
#         print(f"{self.name} лает: Гав-гав!")

#     def eat(self):
#         print(f"{self.name} ест мясо.")

#     def getDescription(self):
#         return f"Это собака по имени {self.name}."

# class Cat(Animal):
#     def makeNoise(self):
#         print(f"{self.name} мяукает: Мяу-мяу!")

#     def eat(self):
#         print(f"{self.name} ест рыбу и молоко.")

#     def getDescription(self):
#         return f"Это кошка по имени {self.name}."

# class Bear(Animal):
#     def makeNoise(self):
#         print(f"{self.name} рычит: Рррр!")

#     def eat(self):
#         print(f"{self.name} ест мед и рыбу.")

#     def getDescription(self):
#         return f"Это медведь по имени {self.name}."

# class Veterinarian:
#     def treatAnimal(self, animal):
#         print(f"На прием пришло животное: {animal.name}")
#         print(animal.getDescription())

# animals = [
#     Dog("Бобик"),
#     Cat("Мурка"),
#     Bear("Миша")
# ]

# vet = Veterinarian()

# for animal in animals:
#     vet.treatAnimal(animal)

# for animal in animals:
#     animal.makeNoise()
#     animal.eat()

# задание 3
class Product:
    def __init__(self, name, price, weight):
        self.__name = name
        self.__price = price
        self.__weight = weight

    def getName(self):
        return self.__name

    def setName(self, name):
        self.__name = name

    def getPrice(self):
        return self.__price

    def setPrice(self, price):
        self.__price = price

    def getWeight(self):
        return self.__weight

    def setWeight(self, weight):
        self.__weight = weight

class Buy(Product):
    def __init__(self, name, price, weight, quantity):
        super().__init__(name, price, weight)
        self.__quantity = quantity
        self.__totalPrice = price * quantity
        self.__totalWeight = weight * quantity

    def getQuantity(self):
        return self.__quantity

    def setQuantity(self, quantity):
        self.__quantity = quantity
        self.__totalPrice = self.getPrice() * quantity
        self.__totalWeight = self.getWeight() * quantity

    def getTotalPrice(self):
        return self.__totalPrice

    def getTotalWeight(self):
        return self.__totalWeight

class Check(Buy):
    def __init__(self, name, price, weight, quantity):
        super().__init__(name, price, weight, quantity)

    def printCheck(self):
        print("Информация о товаре:")
        print(f"Название: {self.getName()}")
        print(f"Цена за единицу: {self.getPrice()} р.")
        print(f"Вес за единицу: {self.getWeight()} кг")
        print("\nИнформация о покупке:")
        print(f"Количество: {self.getQuantity()} шт.")
        print(f"Общая цена: {self.getTotalPrice()} р.")
        print(f"Общий вес: {self.getTotalWeight()} кг")

product = Product("Яблоки", 50, 0.2)
buy = Buy("Яблоки", 50, 0.2, 10)
check = Check("Яблоки", 50, 0.2, 10)

check.printCheck()