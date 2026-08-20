
roller_skates = []
count_people = []

count_roller_skates = int(input("Кол-во роликов: "))


for i in range(count_roller_skates):
    roller_size = int(input(f"Размер {i + 1}-ой пары: "))
    roller_skates.append(roller_size)

answer_count_people = int(input(f"\nКол-во человек: "))

for  a in range(answer_count_people):
    foot_size = int(input(f"Размер ноги человека {a + 1}: "))
    count_people.append(foot_size)


ride_people_count = 0

for i_roller in roller_skates:
    for i in range(len(count_people)):
        if i_roller == count_people[i]:
            ride_people_count += 1
            count_people.pop(i)
            break

print(f"Наибольшее количество людей, которые могут взять ролики: {ride_people_count}")





