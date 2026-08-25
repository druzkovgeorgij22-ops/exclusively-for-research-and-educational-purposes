import random

class KillError(Exception):
    pass

class DrunkError(Exception):
    pass

class CarCrashError(Exception):
    pass

class GluttonyError(Exception):
    pass

class DepressionError(Exception):
    pass


class Karma:

    def one_day(self):
        error_list = [KillError, DrunkError, CarCrashError, GluttonyError, DepressionError]
        num = 2
        if num == random.randint(1,100):
             raise random.choice(error_list)('Ошибка')
        return random.randint(1,7)





with open('karma.log', 'a', encoding='utf-8') as file:
    karma = 0
    choice = Karma()
    while karma < 500:
        try:
            karma += choice.one_day()
        except (KillError, DrunkError, CarCrashError, GluttonyError, DepressionError) as e:
            file.write(f'Тип: {type(e).__name__} | Очки кармы: {karma}\n')


