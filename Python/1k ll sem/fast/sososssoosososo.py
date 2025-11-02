# # задача 1
# class Soda():
#     def __init__(self, dop):
#         self.dop = dop
#     def show_my_drinks(self):
#         if self.dop != None:
#             print('Газировка и', self.dop)
#         else:
#             print('Обычная газировка')
#     def set_dop(self, dop):
#         if len(dop) >= 3:
#             self.dop = dop
#     def get_dop(self):
#         return self.dop

# s1 = Soda('сахар')
# s2 = Soda(None)

# s1.show_my_drinks()
# s2.set_dop('трубочка')
# s2.show_my_drinks()
# print(s2.get_dop())

# # задача 2
# class KgToPounds:
#     def __init__(self, kg):
#         self._kg = kg
    
#     @property
#     def kg(self):
#         return self._kg
    
#     def kg_(self, new_value):
#         self._kg = new_value
    
#     def to_pounds(self):
#         return self._kg * 2.20462

# obj = KgToPounds(10)
# print(f"{obj.kg} кг равно {obj.to_pounds()} фунтам")

# # #задача 4
# class Route:
#     def __init__(self, initial_point, final_point, route_id, distance):
#         self.initial_point = initial_point
#         self.final_point = final_point
#         self.route_id = route_id
#         self.distance = distance

#     def get_initial_point(self):
#         return self.initial_point

#     def get_final_point(self):
#         return self.final_point

#     def get_route_id(self):
#         return self.route_id

#     def get_distance(self):
#         return self.distance

#     def set_initial_point(self, point):
#         self.initial_point = point

#     def set_final_point(self, point):
#         self.final_point = point

#     def set_route_id(self, id):
#         self.route_id = id

#     def set_distance(self, dist):
#         self.distance = dist

#     def calculate_average_time(self, speed):
#         return self.distance / speed

#     def calculate_average_speed(self, time):
#         return self.distance / time

# route = Route("Нью-Йорк", "Чикаго", "R1", 900)
# avg_time = route.calculate_average_time(100)
# avg_speed = route.calculate_average_speed(200)
# print(f"Среднее время в пути: {avg_time}")
# print(f"Средняя скорость: {avg_speed}")
