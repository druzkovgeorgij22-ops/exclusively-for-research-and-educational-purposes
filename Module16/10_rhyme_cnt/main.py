n = int(input("Количество человек: "))
k = int(input("Какое число в считалке? "))

print(f"\nЗначит, выбывает каждый {k}-й человек\n")

people = list(range(1, n + 1))
start_index = 0

while len(people) > 1:
    print(f"Текущий круг людей: {people}")
    print(f"Начало счёта с номера {people[start_index]}")

    index_to_remove = (start_index + k - 1) % len(people)
    removed = people.pop(index_to_remove)

    print(f"Выбывает человек под номером {removed}\n")


    if index_to_remove >= len(people):
        start_index = 0
    else:
        start_index = index_to_remove

print(f"Остался человек под номером {people[0]}")