vowels = ["а", "е", "ё", "и", "о", "у", "ы", "э", "ю", "я"]

text = input("Введите текст: ")
print("Список гласных букв:", end="")
list_vowels = [i_vowels for i_vowels in text if i_vowels in vowels]
print(list_vowels)
print("Длина списка: ",len(list_vowels))