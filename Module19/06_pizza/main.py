quantity_orders = int(input("Введите кол-во заказов: "))

orders = {}
for i_order in range(quantity_orders):
    people_order = input(f"{i_order + 1} заказ: ").split()
    name = people_order[0].strip().title()
    pizza = people_order[1].strip().title()
    count = int(people_order[2])

    if name in orders and pizza in orders[name]:
        orders[name][pizza] += count
    elif name in orders:
        orders[name][pizza] = count
    else:
        orders[name] = {pizza : count}

print(sorted(orders.items()))

