text = input("Введите строку: ")

index_left = text.index("h")
index_right = text.rindex("h")

print(f"Развёрнутая последовательность между первым и последним h:{text[index_right-1:index_left:-1]}.")