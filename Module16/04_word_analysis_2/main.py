text = input("Введите текст: ").lower()

palindrome = ""
for i_sym in text:
    palindrome = i_sym + palindrome

if palindrome == text:
    print("Слово является палиндромом")
else:
    print("Слово не является палиндромом")
