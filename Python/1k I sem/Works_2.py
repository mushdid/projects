# 9 номер
# letters = ["А - энергия начала любых дел, стремление к карьерному и духовному росту.",
# "Б - желание обрести благополучие и щедрость в отношениях с людьми.",
# "В - реализм и общительность, хорошие способности к творчеству.",
# "Г - потребность изучать природу вещей и умение организовывать разные предприятия.",
# "Д - способности к экстрасенсорике, желание создать семейный уют и комфорт.",
# "Е - хорошая интуиция и проницательность, внешняя красота и страстность.",
# "Ж - подверженность страстям и любовь к дорогим вещам.",
# "З - предпочитают уединенный образ жизни, закрыты для большинства людей.",
# "И - мягкая натура полная романтизма, не практичны, но привлекательны для людей.",
# "К - любители бросаться из крайности в крайность, выносливы и требуют уважения к себе.",
# "Л - артистические способности, целеустремленность, желание служить людям.",
# "М - заботливость и застенчивость, желание всегда быть в центре внимания.",
# "Н – бунтари по натуре, но усердны в работе и честно делают свое дело.",
# "О - умеют «делать деньги», чувствуют тенденции современной жизни.",
# "П - очень ценят привлекательный внешний вид, часто зависят от обстоятельств.",
# "Р - авантюризм и желание жить страстями, а не реальными поступками.",
# "С - стремятся к власти, активный человек, показывающий здравость в суждениях.",
# "Т - не умеют выделять главное в жизни, лучше всего чувствуют себя в творческой среде.",
# "У - великодушны, желают помогать людям, не стремятся к жизни в обществе.",
# "Ф - любят внешнюю красоту больше, чем духовное наполнение.",
# "Х - независимы в суждениях, ведут правильный образ жизни.",
# "Э – проницательны и умны, умеют произвести приятное впечатление",
# "Ю – расчетливые и холодные натуры, умеющие скрывать свои истинные помыслы.",
# "Я - испытывают большую потребность в любви и одобрении окружающих людей."]
# b = []
# c = 0
# a = input()
# a = a.upper()
# for i in range(len(a)):
#    b += a[i]
# b = sorted(b)
# for u in range(len(b)):
#    for z in range(len(letters)):
#         if b[u] in letters[z]:
#             print(letters[z])

# a = input()
# b = input()
# fi = a.split(', ')
# se = b.split(', ')
# if '22' in fi or '23' in fi or '24' in fi or '25' in fi or '26' in fi:
#     print(fi.count('22') + fi.count('23') + fi.count('24') + fi.count('25') + fi.count('26'))
# if '22' in se or '23' in se or '24' in se or '25' in se or '26' in se:
#     print(se.count('22') + se.count('23') + se.count('24') + se.count('25') + se.count('26'))
# print(fi.count('22') + fi.count('23') + fi.count('24') + fi.count('25') + fi.count('26') + se.count('22') + se.count('23') + se.count('24') + se.count('25') + se.count('26'))





# # 1
# a = input()
# print('Код региона:', a[:2])
# print('Год выдачи:', a[2:4])
# print('Номер паспорта:', a[5:])
# # 2
# a = int(input())
# b = int(input())
# c = int(input())
# print(a + b + c)
# # 3
# a = int(input())
# b = a + 1
# c = a - 1
# print(f"The next number for the number {a} is {b}.")
# print(f"The previous number for the number {a} is {c}.")
# # 4
# a = int(input())
# b = int(input())
# c = round((a * 1000) / b, 2)
# print(f'Вес куска составил {c} грамм')
# # 5
# a = int(input())
# b = int(input())
# print(b // a)
# print(b % a)
# # 6
# a = int(input())
# b = int(input())
# c = int(input())
# print(round(a / 2 + 0.1) + round(b / 2 + 0.1) + round(c / 2 + 0.1))
# # 7
# a = int(input())
# b = int(input())
# c = ((a ** 2) + (b ** 2)) ** 0.5
# print("Гипотенуза:", round(c, 3))
# # 8
# a = str(input())
# print("Ответ:", a[-1])
# # 9
# a = int(input())
# u = 540 + (45 * a) + (((a - 1) // 2) * 15) + (round((a - 1) / 2 + 0.1 ) * 5)
# print((u // 60), (u % 60))
# # 10
# x = float(input())
# print("Ответ:", int(x * 10) % 10)



# #1
# n = int(input())
# m = int(input())
# k = int(input())
# if k < m * n and (k % m == 0 or k % n == 0):
#     print("YES")
# else:
#     print("NO")

# # 2
# a = input()
# b = input()
# c = input()
# d = input()
# if d != a and d != b and d != c:
#     print("Красимся!")
# else:
#     print("Нужен новый цвет!")

# # 3
# prod = 'продукты'
# apts = 'аптеки'
# a = input()
# b = int(input())
# if a == prod:
#     res = b / 100 * 3
# elif a == apts:
#     res = b / 100 * 5
# else:
#     res = b / 100
# if res <= 1000:
#     print("Кэшбэк:", res)
# else:
#     print("Кэшбэк: 1000")

# # 4
# cas = 'обычный'
# vip = 'премиум'
# s = input()
# t = input()
# c = 0
# if t == 'обычный':
#     c = len(s)
#     res = c * 2
#     if c > 50:
#         res += 10
# if t == 'премиум':
#     c = len(s)
#     res = c * 3
#     if c > 50:
#         res += 15
# print(res)

# # 5
# a = int(input())
# b = int(input())
# c = 0
# if a > 94 or b > 94:
#     c += 2
# if a > 79 and b > 79:
#     c += 1
# if c > 1:
#     print("Бюджет")
# elif c > 0:
#     print("Скидка")
# else:
#     print("Не поступил")

# # 6
# M = int(input())
# N = int(input())
# x = int(input())
# y = int(input())
# print(min(x, y, min(N, M) - x, max(N, M) - y))

# # 7
# a = int(input())
# b = int(input())
# c = int(input())
# print(min(a, b, c))

# # 8
# a = int(input())
# if a % 4 == 0 and a % 100 != 0:
#     print('YES')
# elif a % 400 == 0:
#     print('YES')
# else:
#     print('NO')

# # 5
# a = input()
# b = input()
# c = 0
# for z in range(len(a)):
#     if a[z] == b:
#         c += 1
# print(c)

# # 6
# res = 0
# a = int(input())
# for z in range(a):
#     res = res + int(input())
# print(res)

# # 7
# sum1 = 0
# n = int(input())
# for j in range(1, n + 1):
#     sum1 += j
# for i in range(n - 1):
#     sum1 -= int(input())
# print(sum1)

# # 8
# n = int(input())
# for i in range(n):
#     for j in range(1, i + 2):
#         print(j, end = '')
#     print()

# # 9
# n = int(input())
# f = 1
# while n > 1:
#     f *= n
#     n -= 1
# print(f)

# # 10
# n = int(input())
# su = 1
# cu = 1
# for i in range(2, n + 1):
#     cu *= i
#     su += cu
# print(su)

# # 11
# n = input()
# print(n[::-1])


# # 1
# a = input().split(', ')
# b = input().split(', ')
# c = 0
# sc = 0
# fi = [int(s) for s in a]
# se = [int(s) for s in b]
# for i in range(len(fi)):
#     if fi[i] >= 22 and fi[i] <= 26:
#         c += 1
# for i in range(len(se)):
#     if se[i] >= 22 and se[i] <= 26:
#         sc += 1
# print(c)
# print(sc)
# print(c + sc)

# # 2
# a = input().split(', ')
# a = [float(s) for s in a]
# print(len(a))
# print(max(a) - min(a))
# print(sum(a))

# # 3
# a = input().split(', ')
# b = input().split(', ')
# fi = [float(s) for s in a]
# se = [float(s) for s in b]
# th = []
# for z in range(len(fi)):
#     th.append(se[z] - fi[z])
# res = sum(th) / len(th)
# print("Ответ:", res)

# # 1
# a = input()[8::].split(' ')
# b = input()[12::]
# c = input()[12::]
# print('Ответ:', ((a.count(b) + a.count(c)) * 100) / len(a))

# # 2
# a = input()
# b = int(input())
# for z in range(b):
#     c = input().split(' ')
#     a = a.replace(c[0], c[1])
# print(a. replace(',', ';'))

# # 3
# months = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентябра', 'октября', 'ноября', 'декабря']
# a = input().split('.')
# a = [int(s) for s in a]
# print(f'{a[0]} {months[a[1] - 1]} {a[2]} года')


# # 1
# mx = 0
# n = int(input()[2::])
# m = int(input()[2::])
# lst = [[int(input()) for j in range(m)] for i in range(n)]
# for i in range(n):
#     if mx < sum(lst[i]):
#         mx = sum(lst[i])
#         c = i
# print('Сумма очков:', mx)
# print('Номер победителя:', c)

# # 2
# names = [
#     ["Центральный парк", "Музей искусств", "Кафе на углу", "Стадион", "Библиотека", "Торговый центр", "Ресторан", "Кинотеатр", "Театр", "Зоопарк"],
#     ["Площадь Победы", "Сквер у Дворца", "Картинная галерея", "Филармония", "Спортзал", "Бассейн", "Парк аттракционов", "Детская площадка", "Стадион", "Научный центр"],
#     ["Университет", "Городской пляж", "Торговая улица", "Кофейня", "Магазин книг", "Памятник героям", "Футбольное поле", "Автопарк", "Туристический информационный центр", "Станция метро"],
#     ["Краеведческий музей", "Цирк", "Выставочный зал", "Парк культуры", "Зеленая зона", "Площадка для барбекю", "Сад камней", "Фонтан", "Ледовый дворец", "Картинг"],
#     ["Рынок", "Гастроном", "Супермаркет", "Магазин одежды", "Салон красоты", "Парикмахерская", "Аптека", "Банк", "Офис туристической компании", "Клиника"],
#     ["Кинотеатр под открытым небом", "Спортивная площадка", "Теннисный клуб", "Велосипедная дорожка", "Пешеходная зона", "Детский сад", "Школа искусств", "Молодежный центр", "Клуб по интересам", "Творческая мастерская"],
#     ["Памятник культуры", "Исторический музей", "Национальный парк", "Экологическая тропа", "Обсерватория", "Космический центр", "Ферма с животными", "Сад растений", "Заповедник", "Лесопарк"],
#     ["Арт-галерея", "Клуб любителей книг", "Танцевальная студия", "Фитнес-клуб", "Школа танцев", "Мастерская по керамике", "Кулинарная школа", "Студия живописи", "Клуб настольных игр", "Боулинг"],
#     ["Площадь театра", "Улица художников", "Река с прогулочными катерами", "Мост через реку", "Променад у моря", "Смотровая площадка", "Пункт проката велосипедов", "Гриль-бар", "Летний кинотеатр", "Площадка для йоги"],
#     ["Городская библиотека", "Научная лаборатория", "Технический музей", "Клуб путешественников", "Семейный центр отдыха", "Пункт обмена книгами", "Коворкинг-центр", "Информационный центр для молодежи", "Выставка собак", "Спасательная станция"]
# ]

# districts = [
#     "Лунный Городок",
#     "Зелёная Долина",
#     "Солнечный Парк",
#     "Речной Берег",
#     "Туманные Улицы",
#     "Звёздный Квартал",
#     "Сказочный Лес",
#     "Горы Мечты",
#     "Ветеринарный Площадь",
#     "Мистический Остров"
# ]

# 1

class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def insert_node(root, key):
    if root is None:
        return TreeNode(key)
    else:
        if key < root.key:
            root.left = insert_node(root.left, key)
        else:
            root.right = insert_node(root.right, key)
    return root

def create_tree_in_order(sentence):
    words = sentence.split()
    root = None
    for word in words:
        root = insert_node(root, word)
    return root

def create_tree_in_reverse_order(sentence):
    words = sentence.split()[::-1]
    root = None
    for word in words:
        root = insert_node(root, word)
    return root

# Пример использования
sentence = "я обязательно сдам Информационные технологии"
tree_in_order = create_tree_in_order(sentence)
reverse_sentence = "технологии Информационные сдам обязательно я"
tree_in_reverse_order = create_tree_in_reverse_order(reverse_sentence)

print("Дерево в исходном порядке:")
print(tree_in_order.key)
print("Дерево в обратном порядке:")
print(tree_in_reverse_order.key)