class figures:
    def __init__(self, name='Фигура', color='Цвет', angles=0):
        self.name = name
        self.color = color
        self.angles = angles
    def figure(self):
        return 'Это фигура'
    def angles_count(self):
        return self.angles
fig1 = figures("Треугольник", "Синий", 3)
fig2 = figures(None, "Красный", 28)
print(fig1.color)
print(fig2.angles_count())
print(fig1.__dict__)