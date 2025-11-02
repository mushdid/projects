# # здадача 1
# class Person:
#     def __init__(self, name, surname):
#         self.name = name
#         self.surname = surname
    
#     @property
#     def fullname(self):
#         return f"{self.name} {self.surname}"
    
#     @fullname.setter
#     def fullname(self, fullname1):
#         fullname1 = fullname1.split(' ')
#         fullname1 = list(fullname1)
#         name = fullname1[0]
#         surname = fullname1[1]
#         self.name = name
#         self.surname = surname

# persona = Person('Александр','Ватиков')
# print(persona.fullname)

# persona.fullname = 'Паша Локин'
# print(persona.fullname)

# задача 2

class Component:
    def __init__(self, value):
        self.value = value

    def intensity(self):
        return self.value / 255

class RedComponent(Component):
    pass

class GreenComponent(Component):
    pass

class BlueComponent(Component):
    pass

class Color:
    def __init__(self, red, green, blue):
        self.red = RedComponent(red)
        self.green = GreenComponent(green)
        self.blue = BlueComponent(blue)

    def hexcode(self):
        return f'#{self.red.value:02X}{self.green.value:02X}{self.blue.value:02X}'

    def rgb(self):
        return (self.red.value, self.green.value, self.blue.value)

    def intensity(self):
        return sum((component.intensity() for component in (self.red, self.green, self.blue))) / 3

    def luminance(self):
        return 0.2126 * self.red.intensity() + 0.7152 * self.green.intensity() + 0.0722 * self.blue.intensity()


color = Color(255, 128, 0)
print(color.hexcode())
print(color.rgb())
print(color.intensity())
print(color.luminance())