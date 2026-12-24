from functools import reduce
sozlar = ["bexi", "nok", "uzum","karam"]
natija = reduce(lambda x, y: max(x, y, key=len), sozlar)
print(natija)