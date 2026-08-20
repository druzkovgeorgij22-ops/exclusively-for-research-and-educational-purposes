goods = {
    'Лампа': '12345',
    'Стол': '23456',
    'Диван': '34567',
    'Стул': '45678',
}

store = {
    '12345': [
        {'quantity': 27, 'price': 42},
    ],
    '23456': [
        {'quantity': 22, 'price': 510},
        {'quantity': 32, 'price': 520},
    ],
    '34567': [
        {'quantity': 2, 'price': 1200},
        {'quantity': 1, 'price': 1150},
    ],
    '45678': [
        {'quantity': 50, 'price': 100},
        {'quantity': 12, 'price': 95},
        {'quantity': 43, 'price': 97},
    ],
}
def get_report(list1, list2):
    report = dict()
    count_quantity = 0
    total_price = 0

    for name in list1.keys():
        count_quantity = 0
        total_price = 0
        articul = list1[name]

        for i_key in list2[articul]:
            total_price += i_key['price'] * i_key['quantity']
            count_quantity += i_key['quantity']
            report[name] = {
                'quantity': count_quantity,
                'price': total_price,
            }
    return report


warehouse_data = get_report(goods, store)

for product, info in warehouse_data.items():
    print(f"{product} {info['quantity']} штук, стоимость: {info['price']:} рубля.")
