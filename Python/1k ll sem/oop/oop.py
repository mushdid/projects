# # Задача 1

# class Figure:
#     def __init__(self, type_fig = 'ellipse', color = 'red'):
#         type_fig = type_fig
#         color = color
# fig1 = Figure()
# fig1.start_pt = (10, 5)
# fig1.end_pt = (100, 20)
# fig1.color = 'blue'
# print(Figure.__dict__)
# print(fig1)

# # Задача 2 и 3

# class Rectangle:
#     def __init__(self, width = 1, height = 1, x = 0, y = 1):
#         width = width
#         height = height
#         x = x
#         y = y
#     def area(self):
#         res = self.width * self.height
#         return res
#     def perimeter(self):
#         res = 2 * self.width + 2 * self.height
#         return res

# rect1 = Rectangle()
# rect1.width = 5
# rect1.height = 3
# print('rect1 width =', rect1.width, 'rect1 height =', rect1.height, rect1.area, rect1.perimeter)
# rect2 = Rectangle()
# rect2.width = int(input())
# rect2.height = int(input())
# rect2.x = int(input())
# rect2.y = int(input())
# print('rect2 = ', rect2.width, rect2.height, rect2.x, rect2.y, rect1.area, rect1.perimeter)
# rect3 = Rectangle()
# rec3_data = open('data.txt', 'r').split(',')
# rect3.width = rec3_data[0]
# rect3.height = rec3_data[1]
# rect3.x = rec3_data[2]
# rect3.y = rec3_data[2]
# print('rect3 = ', rect3.width, rect3.height, rect3.x, rect3.y, rect1.area, rect1.perimeter)

# Задание 4
class Person:
    def __init__(self, name = 'Имя', work = 'Работа', city = 'Город'):
        name = name
        work = work
        city = city
    def change_work(self):
        self.work = input('Новая работа: ')
        return self.work
    def change_city(self):
        self.city = input('Новый город: ')
        return self.city

p1 = Person()
p1.name = 'Павел'
p1.work = 'Тренер'
p1.city = 'Иркутск'
p2 = Person()
p2.name = 'Анастасия'
p2.work = 'Бухгалтер'
p2.city = 'Москва'
print('1.', p1.name, p1.work, p1.city)
print('2.', p2.name, p2.work, p2.city)
p1.change_city()
p1.change_work()
p2.change_city()
p2.change_work()
print('Новые данные:')
print('1.', p1.name, p1.work, p1.city)
print('2.', p2.name, p2.work, p2.city)