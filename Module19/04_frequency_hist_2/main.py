def counting_letters_in_text(dict_text):
    char_frequency = {}
    for char in dict_text:
        char_frequency[char] = char_frequency.get(char, 0) + 1
    return char_frequency

def inverted_dictionary(dic):
    inverted_dict ={}
    for i_sym, char in dic.items():
        if char in inverted_dict:
            inverted_dict[char].append(i_sym)
        else:
            inverted_dict[char] = [i_sym]
    return  inverted_dict


text = input("Введите текст: ")
temp_text = counting_letters_in_text(text)

print("Оригинальный словарь частот:")
for i_sym, i_char in sorted(temp_text.items()):
    print(f"{i_sym} : {i_char} ")

temp_text_2  = inverted_dictionary(temp_text)
print("Инвертированный словарь частот: ")
for i_char, i_sym in sorted(temp_text_2.items()):
    print(f"{i_char} : {i_sym}")