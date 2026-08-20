n = int(input("Кол-во чисел: "))

numbers = []
for i_num in range(n):
    number = int(input(f"Число: "))
    numbers.append(number)

print(f"Последовательность: {numbers}")

best_start = n
for start in range(n):
    is_symmetric = True
    left = start
    right = n - 1

    while left < right:
        if numbers[left] != numbers[right]:
            is_symmetric = False
            break
        left += 1
        right -= 1

    if is_symmetric:
        best_start = start
        break

to_add = []
for i in range(best_start - 1, -1, -1):
    to_add.append(numbers[i])

print(f"Нужно приписать чисел: {len(to_add)}")
print(f"Сами числа: {to_add}")