nice_list = [[[1, 2, 3], [4, 5, 6], [7, 8, 9]],
             [[10, 11, 12], [13, 14, 15], [16, 17, 18]]]

izi_list_bro = [ original_num for i_list_num in nice_list for in_num in i_list_num  for original_num in in_num]
print(izi_list_bro)