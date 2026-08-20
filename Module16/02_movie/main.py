def safe_int_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Ошибка! Нужно ввести целое число:")

films = ['Крепкий орешек', 'Назад в будущее', 'Таксист',
         'Леон', 'Богемская рапсодия', 'Город грехов',
         'Мементо', 'Отступники', 'Деревня']


many_movies = safe_int_input("Сколько фильмов хотите добавить? ")

my_films  = []
for num in range(many_movies):
    film = input("Введите название фильма: ")
    if film in films:
        my_films.append(film)
    else:
        print("Этого фильма нету в списке!")




print(f"Ваш список любимых фильмов: {my_films}")
