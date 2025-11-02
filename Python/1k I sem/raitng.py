site = input("Введите название города ")
if site == "Омегаполис":
    site = 'omegapolis'
if site == "Ривия":
    site = 'riviya'

positive = open("positive.txt", "w+") # файл для позитивных отзывов
negative = open("negative.txt", "w+") # файл для негативных отзывов
positive.close
negative.close

import requests

a = f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_locations/' # locations
b = f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_stats_by_id/?id={id}' # stats
c = f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_average_visits_by_id/?id={id}' # avg_visits
d = f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_reviews_by_id/?id={id}' # reviews

url_locations = requests.get(a).json()

for z in range(url_locations['count']): # перебор 1го уровня - локации
    id = url_locations['locations'][z]['id'] # выкавыривание id-шника из locations
    url_stats = requests.get(f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_stats_by_id/?id={id}').json() # получение stats
    for i in range(len(url_stats['ratings'])): # перебор 2го уровня - отзывы
        if url_stats['ratings'][i] <= 3: # если на отзыве i в stats больше 3, то
            negative = open("negative.txt", "a+")
            reviews = requests.get(f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_reviews_by_id/?id={id}').json() # получение отзыва i
            negative.write(reviews[i]['review']) # запись негативного отзыва из reviews
            negative.close
        else:
            positive = open("positive.txt", "a+")
            reviews = requests.get(f'https://yupest2.pythonanywhere.com/api/v2.0/{site}/get_reviews_by_id/?id={id}').json() # получение отзыва i
            positive.write(reviews[i]['review']) # запись позитивного отзыва из reviews
            positive.close

# не работает

