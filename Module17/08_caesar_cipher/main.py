def encrypted_text(text,k):
    alphabet = [chr(i) for i in range(1072, 1104)]
    encrypted = ""
    for sym in text:
        if sym not in alphabet:
            encrypted += sym
        else:
            index = alphabet.index(sym)
            encrypted += alphabet[(index + k) % len(alphabet)]
    return  encrypted





text = input("Введите сообщение: ")
k = int(input("Введите сдвиг: "))

print(encrypted_text(text,k))


