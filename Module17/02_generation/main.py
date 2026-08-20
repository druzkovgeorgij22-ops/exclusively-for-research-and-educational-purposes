n = int(input("Введите число: "))

list_n = [ ( 1 if x % 2 == 0  else x % 5)  for x in range(n)]
print("Результат:",list_n)

# n = int(input("Введите число: "))
#
# list_n = [ ( 1 if x % 2 == 0  else i % 5)  for x, i in enumerate(range(n))]
# print("Результат:",list_n)  'это если чисто по индексам двигаться)