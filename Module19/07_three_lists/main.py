def method_one(list1,list2,list3):
    final_list = []
    general_list = list1 + list2 + list3
    for i_num in general_list:
        if i_num in list1 and i_num in list2 and i_num in list3:
            if i_num not in final_list:
                final_list.append(i_num)
    return final_list

def method_two(list1,list2,list3):
    final_list = []
    for i_num in list1:
        if i_num not in list2 and i_num not in list3:
            final_list.append(i_num)
    return final_list

array_1 = [1, 5, 10, 20, 40, 80, 100]
array_2 = [6, 7, 20, 80, 100]
array_3 = [3, 4, 15, 20, 30, 70, 80, 120]

def method_sets_one(list1,list2,list3):
    final_list = set(list1) & set(list2) & set(list3)
    return set(final_list)


def method_sets_two(list1,list2,list3):
    final_list = set(list1).difference(list2,list3)
    return set(final_list)

print("\nВывод:\nЗадача 1:")
print("-Решение без множеств:", len(method_one(array_1,array_2,array_3)))
print("-Решение c множествами:", len(method_sets_one(array_1,array_2,array_3)))
print("\nВывод:\nЗадача 2:")
print("-Решение без множеств:", len(method_two(array_1,array_2,array_3)))
print("-Решение c множествами:", len(method_sets_two(array_1,array_2,array_3)))