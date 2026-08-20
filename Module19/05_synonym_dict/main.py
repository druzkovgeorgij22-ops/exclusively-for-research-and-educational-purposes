def synonym_dict(text,sym_dict):
    if text in sym_dict:
        return f"Синоним: {sym_dict[text].capitalize()}"
    else:
        for i_key, i_value in sym_dict.items():
            if text == i_value:
                return f"Синоним: {i_key.capitalize()}"
        else:
            return "Такого слова нету в словаре."


print("_____Синонимы_______")
synonym = {}
quantity_words =  int(input("Кол-во пар слов? "))
for i_par in range(quantity_words):
    synonyms = input("Введите слова через дефис: ").split("-")
    print(f"{i_par + 1} пара {synonyms[0]} - {synonyms[1]}")
    synonym[synonyms[0].strip().lower()] = synonyms[1].strip().lower()


while True:
    word = input("Введите слово: ").lower()
    if word == "exit":
        break
    print(synonym_dict(word,synonym))


