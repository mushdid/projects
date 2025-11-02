res = open("na_ea.txt", "w+")
res.close

import requests

for x in range(1, 100):
    a = requests.get(f'https://yupest2.pythonanywhere.com/api/v1.0/movies/{x}').json()
    print(a['records'][0])






















# res = open("na_ea.txt", "a+")
# res2 = res.read()
# print(res2)