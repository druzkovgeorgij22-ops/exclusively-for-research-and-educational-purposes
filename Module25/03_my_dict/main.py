class MyDict(dict):
    """
        Пользовательский класс словаря.
        Наследуется от стандартного dict, но при использовании метода get
        возвращает 0 вместо None, если ключ не найден.
        """

    def get(self, key, default=0):
        """
                Возвращает значение по ключу.
                Если ключ отсутствует в словаре, возвращает значение default (по умолчанию 0).
                """

        return super().get(key, default)

m = MyDict()
m['apple'] = 50
print(m.get('22'))
print(m.get('apple'))
print(m.get('222'))