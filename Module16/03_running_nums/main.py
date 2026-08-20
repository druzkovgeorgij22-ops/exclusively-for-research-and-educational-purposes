my_list = [1, 2, 3, 4, 5]

new_my_list = []
k = int(input("Сдвиг: "))

for i_num in range(len(my_list)):

    my_index = (i_num - k ) % len(my_list)
    new_my_list.append(my_list[my_index])
print(f"Изночальный список: {my_list}")
print(f"Сдивнутый список: {new_my_list}")

# Есть еще один способо универсальный через срезы.

my_list = [1, 2, 3, 4, 5]

shift = int(input("Сдвиг: "))

my_list[:] = my_list[-shift:] + my_list[:-shift]
print(f"Сдвинутый список: {my_list}")
