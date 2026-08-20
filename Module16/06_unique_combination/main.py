def merge_sorted(list_1,list_2):

    for i_first in range(len(list_2)):
        if list_2[i_first]  not in list_1:
            list_1.append(list_2[i_first])

    for i_num in range(len(list_1)):
        for i_second in range(len(list_1) - 1 - i_num  ):
            if list_1[i_second] > list_1[i_second + 1]:
             list_1[i_second], list_1[i_second + 1] = list_1[i_second + 1], list_1[i_second]

    return list_1






list1 = [1, 3, 5, 7, 9]
list2 = [2, 4, 5, 6, 8, 10]
print(merge_sorted(list1,list2))

