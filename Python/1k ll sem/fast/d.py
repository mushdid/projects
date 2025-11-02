# # задание 1
# from abc import ABC, abstractmethod

# class Dinosaur(ABC):
#     @abstractmethod
#     def get_personal_name(self):
#         pass
    
#     @abstractmethod
#     def get_breed(self):
#         pass
    
#     @abstractmethod
#     def get_height(self):
#         pass
    
#     @abstractmethod
#     def get_weight(self):
#         pass
    
#     @abstractmethod
#     def get_diet(self):
#         pass

# class Carnivore(Dinosaur):
#     def __init__(self, personal_name, breed, height, weight):
#         self.personal_name = personal_name
#         self.breed = breed
#         self.height = height
#         self.weight = weight
        
#     def get_personal_name(self):
#         return self.personal_name
    
#     def get_breed(self):
#         return self.breed
    
#     def get_height(self):
#         return self.height
    
#     def get_weight(self):
#         return self.weight
    
#     def get_diet(self):
#         return "Плотоядный"

# class Herbivore(Dinosaur):
#     def __init__(self, personal_name, breed, height, weight):
#         self.personal_name = personal_name
#         self.breed = breed
#         self.height = height
#         self.weight = weight
        
#     def get_personal_name(self):
#         return self.personal_name
    
#     def get_breed(self):
#         return self.breed
    
#     def get_height(self):
#         return self.height
    
#     def get_weight(self):
#         return self.weight
    
#     def get_diet(self):
#         return "Травоядный"

# class DinosaurPark:
#     def __init__(self):
#         self.dinosaurs = []
    
#     def add_dinosaur(self, dinosaur):
#         self.dinosaurs.append(dinosaur)
    
#     def list_dinosaurs(self):
#         print("Все динозавры в парке:")
#         for dino in self.dinosaurs:
#             print(f"{dino.get_personal_name()} ({dino.get_breed()}) - {dino.get_diet()}")
    
#     def list_carnivores(self):
#         print("Плотоядные динозавры:")
#         for dino in self.dinosaurs:
#             if isinstance(dino, Carnivore):
#                 print(f"{dino.get_personal_name()} ({dino.get_breed()})")
    
#     def list_herbivores(self):
#         print("Травоядные динозавры:")
#         for dino in self.dinosaurs:
#             if isinstance(dino, Herbivore):
#                 print(f"{dino.get_personal_name()} ({dino.get_breed()})")

# park = DinosaurPark()

# park.add_dinosaur(Carnivore("Рекс", "Тираннозавр", 5.5, 8000))
# park.add_dinosaur(Herbivore("Динки", "Трицератопс", 3.0, 6000))
# park.add_dinosaur(Carnivore("Зубастик", "Велоцираптор", 1.8, 150))
# park.add_dinosaur(Herbivore("Листоед", "Стегозавр", 4.0, 5000))

# park.list_dinosaurs()
# print()
# park.list_carnivores()
# print()
# park.list_herbivores()

# # задание 2
# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __str__(self):
#         return f"({self.x}, {self.y})"
    
#     def __repr__(self):
#         return f"Point({self.x}, {self.y})"


# class Circle:
#     def __init__(self, radius, center):
#         self.radius = radius
#         self.center = center
    
#     def __str__(self):
#         return f"({self.center.x}, {self.center.y}), r = {self.radius}"
    
#     def __repr__(self):
#         return f"Circle(radius={self.radius}, center={repr(self.center)})"


# point = Point(3, 4)
# print(point)

# circle = Circle(5, point)
# print(circle)

# p1 = Point(0, 0)
# c1 = Circle(10, p1)
# print(c1)

# p2 = Point(-2.5, 1.8)
# c2 = Circle(3.2, p2)
# print(c2)

# задача 3
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    
    def __str__(self):
        return f"{self.name}, {self.price}$"
    
    def __repr__(self):
        return f"Item(name='{self.name}', price={self.price})"


class ShoppingCart:
    def __init__(self, items=None):
        self.items = list(items) if items is not None else []
    
    def add(self, item):
        self.items.append(item)
    
    def total(self):
        return sum(item.price for item in self.items)
    
    def remove(self, name):
        self.items = [item for item in self.items if item.name != name]
    
    def __str__(self):
        return "\n".join(str(item) for item in self.items)
    
    def __repr__(self):
        return f"ShoppingCart(items={repr(self.items)})"


item1 = Item("Yogurt", 2)
item2 = Item("Bread", 3)
item3 = Item("Apple", 1)
item4 = Item("Yogurt", 2)

cart = ShoppingCart([item1, item2])
print("Корзина после создания:")
print(cart)
print(f"Общая сумма: {cart.total()}$")
print()

cart.add(item3)
cart.add(item4)
print("Корзина после добавления товаров:")
print(cart)
print(f"Общая сумма: {cart.total()}$")
print()

cart.remove("Yogurt")
print("Корзина после удаления Yogurt:")
print(cart)
print(f"Общая сумма: {cart.total()}$")
print()

empty_cart = ShoppingCart()
print("Пустая корзина:")
print(empty_cart)  # Выведет пустую строку
print(f"Общая сумма: {empty_cart.total()}$")