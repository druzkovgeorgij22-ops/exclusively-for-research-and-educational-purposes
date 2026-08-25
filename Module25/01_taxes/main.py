class Property:
    def __init__(self, price):
        self.__price = price

    def __str__(self):
        return f'Стоимость имущества: {self.__price}'

    def get_price(self):
        return self.__price

    def set_price(self, value):
        self.__price = value


class Apartment(Property):
    def tax(self):
        return self.get_price() / 1000


class Car(Property):
    def tax(self):
        return self.get_price() / 200


class CountryHouse(Property):
    def tax(self):
        return self.get_price() / 500


try:
    money = int(input("Кол-во денег: "))
    price_property = int(input("Цена имущества: "))

    people1 = Car(price_property)
    tax = people1.tax()

    if money >= tax:
        amount_including_tax = money - tax
        print(f"Налог успешно вычтен. Налог составил: {tax}")
        print(f"Остаток денег: {amount_including_tax}")
    else:
        missing_money = tax - money
        print(f'Недостаточно денег для уплаты налога. Вам не хватает: {missing_money}')

except ValueError as e:
    print(e)
