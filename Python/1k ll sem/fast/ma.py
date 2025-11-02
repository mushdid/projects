# # задание 1
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
    
#     def area(self):
#         return 3.14 * (self.radius ** 2)
    
#     def perimeter(self):
#         return 2 * 3.14 * self.radius
    
#     def diameter(self):
#         return 2 * self.radius

# circle1 = Circle(5)

# area = circle1.area()
# print("Площадь круга:", area)

# perimeter = circle1.perimeter()
# print("Периметр круга:", perimeter)

# diameter = circle1.diameter()
# print("Диаметр круга:", diameter)

# # задание 2
# class Pet:

#     def __init__(self, name):
#         self.name = name

#     @property
#     def first_pet(self):
#         print('Первое домашнее животное:', self.name)

#     @property
#     def last_pet(self):
#         print('Последнее домашнее животное:', self.name)

#     @property
#     def num_of_pets(self):
#         print('Количество домашних животных:', len([self.first_pet, self.last_pet]))


# class Retch:

#     def __init__(self, pet):
#         self.pet = pet

#     @property
#     def method_1(self):
#         if hasattr(self.pet, 'first_pet'):
#             self.pet.first_pet
#         else:
#             None

#     @property
#     def method_2(self):
#         if hasattr(self.pet, 'last_pet'):
#             self.pet.last_pet
#         else:
#             None

#     @property
#     def method_3(self):
#         if hasattr(self.pet, 'num_of_pets'):
#             self.pet.num_of_pets
#         else:
#             None


# def main():
#     pet_names = ['Cat', 'Dog']
#     my_pet = Pet(pet_names[0])
#     rech = Retch(my_pet)

#     for i in range(len(pet_names)):
#         if i == 0:
#             print(rech.method_1)
#         elif i == len(pet_names) - 1:
#             print(rech.method_2)
#         else:
#             print(rech.method_3)

# if __name__ == "__main__":
#     main()

# # задание 3
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __repr__(self):
#         return f"Vector({self.x}, {self.y})"

# a = Vector(2, 5)
# b = Vector(-1, 9)
# print(a)
# b.__repr__