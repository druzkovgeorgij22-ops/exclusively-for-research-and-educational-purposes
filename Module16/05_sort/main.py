list_num = [1, 4, -3, 0, 10]

for i_num, fitst_value in enumerate(list_num):
    for i_numm, second_value in enumerate(list_num):
        if fitst_value < second_value:
            list_num[i_num], list_num[i_numm] = list_num[i_numm], list_num[i_num]

print(list_num)