def safe_int_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Ошибка! Нужно ввести целое число:")



quantity_video_card = safe_int_input("Кол-во видокарт: ")

card = []
new_card = []
for num in range(quantity_video_card):
    video_card = safe_int_input(f"Видеокарта {num + 1}: ")
    card.append(video_card)

for cards in card:
    if max(card) > cards:
        new_card.append(cards)

print(f"Старый список видеокарт: {card}")
print(f"Новый список видеокарт: {new_card}")


