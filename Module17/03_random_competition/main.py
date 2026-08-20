import  random

first = [round(random.uniform(5,10),2) for _ in range(20)]
second = [round(random.uniform(5,10),2) for _ in range(20)]

print("Первая команда:",first)
print("Вторая команда:",second)
win_list = [ first[x] if first[x] > second[x] else second[x] for x in range(len(first))]

print("Победители тура:",win_list)

