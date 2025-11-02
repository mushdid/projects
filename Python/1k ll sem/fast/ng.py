# # задание 1
# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __repr__(self):
#         return f"Vector({self.x}, {self.y})"

#     def __eq__(self, other):
#         if isinstance(other, Vector):
#             return self.x == other.x and self.y == other.y
#         elif isinstance(other, tuple) and len(other) == 2:
#             return self.x == other[0] and self.y == other[1]
#         else:
#             return NotImplemented

#     def __ne__(self, other):
#         return not (self == other)

# v1 = Vector(1, 2)
# v2 = Vector(1, 2)
# v3 = Vector(3, 4)
# t1 = (1, 2)

# print(v1 == v2)
# print(v1 == v3)
# print(v1 == t1)
# print(v1 != v3)

# # задание 2
# class Word:
#     def __init__(self, word):
#         self.word = word

#     def __repr__(self):
#         return f"Word('{self.word}')"

#     def __str__(self):
#         return self.word.capitalize()

#     def __eq__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) == len(other.word)
#         return NotImplemented

#     def __ne__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) != len(other.word)
#         return NotImplemented

#     def __gt__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) > len(other.word)
#         return NotImplemented

#     def __lt__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) < len(other.word)
#         return NotImplemented

#     def __ge__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) >= len(other.word)
#         return NotImplemented

#     def __le__(self, other):
#         if isinstance(other, Word):
#             return len(self.word) <= len(other.word)
#         return NotImplemented

# w1 = Word('hello')
# w2 = Word('world')
# w3 = Word('hi')

# print(repr(w1))
# print(str(w1))

# print(w1 == w2)
# print(w1 != w3)
# print(w1 > w3)
# print(w1 < w3)
# print(w1 >= w2)
# print(w1 <= w3)

# задание 3
class FoodInfo:
    def __init__(self, proteins, fats, carbohydrates):
        self.proteins = proteins
        self.fats = fats
        self.carbohydrates = carbohydrates

    def __repr__(self):
        return f"FoodInfo({self.proteins}, {self.fats}, {self.carbohydrates})"

    def __add__(self, other):
        if isinstance(other, FoodInfo):
            return FoodInfo(
                self.proteins + other.proteins,
                self.fats + other.fats,
                self.carbohydrates + other.carbohydrates
            )
        return NotImplemented

    def __mul__(self, n):
        if isinstance(n, (int, float)):
            return FoodInfo(
                self.proteins * n,
                self.fats * n,
                self.carbohydrates * n
            )
        return NotImplemented

    def __truediv__(self, n):
        if isinstance(n, (int, float)):
            return FoodInfo(
                self.proteins / n,
                self.fats / n,
                self.carbohydrates / n
            )
        return NotImplemented

    def __floordiv__(self, n):
        if isinstance(n, (int, float)):
            return FoodInfo(
                self.proteins // n,
                self.fats // n,
                self.carbohydrates // n
            )
        return NotImplemented

f1 = FoodInfo(10, 20, 30)
f2 = FoodInfo(5, 10, 15)

f3 = f1 + f2
print(f3)

f4 = f1 * 2
print(f4)

f5 = f1 / 2
print(f5)

f6 = f1 // 2
print(f6)