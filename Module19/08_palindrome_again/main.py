def сhecking_letters_for_palindromes(text):
    text = text.lower().replace(" ", "")
    temp_text = text
    text_dict = {}
    odd = 0
    for i_sym in temp_text:
        text_dict[i_sym] = text_dict.get(i_sym, 0) + 1
    for i_num in text_dict.values():
        if i_num % 2 != 0:
            odd +=1
        if odd > 1:
            return  "Нельзя сделать палиндромом"
    else:
        return "Можно сделать палиндромом"

words = сhecking_letters_for_palindromes(input("Введите строку:"))
print(words)