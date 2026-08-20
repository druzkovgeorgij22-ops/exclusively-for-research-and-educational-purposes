shop = [
        ['каретка', 1200],
        ['шатун', 1000],
        ['седло', 300],
        ['педаль', 100],
        ['седло', 1500],
        ['рама', 12000],
        ['обод', 2000],
        ['шатун', 200],
        ['седло', 2700]
]

# TODO здесь писать код


detalis_answer = input("Название детали: ")


count_detalis = 0
summ = 0
for i_det in shop:
    if  i_det[0] == detalis_answer:
        summ += i_det[1]
        count_detalis += 1


print(f"Кол-во деталей {count_detalis}")
print(f"Общая стоимость {summ}")
