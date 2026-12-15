# # Завдання 1
# def describe_product(
#         name: str,
#         price: float,
#         currency="грн",
#         available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
#
# describe_product("ноутбук",25000)
# describe_product("ноутбук",25000,"грн",True)
# describe_product(currency = "грн", name = "ноутбук", price = 25000, available = True)
#
# describe_product("ноутбук",25000)
# describe_product("лампа",21.50,"usd",False)
# describe_product(currency = "usd", name = "лампа", price = 21.50, available = False)



# # Завдання 2

# def cafe_order(
#         name_product: str,
#         size_product: str,
#         sugar_count: int,
#         milk = "Без молока",
#         isInCafe = False ):
#
#     print(name_product)
#
#     if size_product.lower() == "малий" or size_product.lower() == "середній" or size_product.lower() == "великий":
#         print(f"{size_product} розмір")
#     else:
#         print("Ви ввели невірний розмір напою. Повторіть замовлення")
#         return -1
#
#     if milk.lower() == "звичайне" or milk.lower() == "вівсяне" or milk.lower() == "мигдальне":
#         print(f"{milk} молоко", end=",")
#     elif milk.lower() == "без молока":
#         print(milk, end=",")
#     else:
#         print("Ви ввели невірнe молоко. Повторіть замовлення")
#         return -1
#
#     if sugar_count > 0:
#         print(f"{sugar_count} ложки цукру")
#     elif sugar_count == 0:
#         print("Без цукру")
#     else:
#         print("Ви ввели невірну кількість цукру. Повторіть замовлення")
#         return -1
#
#     if isInCafe == True:
#         print("В закладі")
#     else:
#         print("З собою")
#
#
# cafe_order("Лате","середній", 2, "вівсяне", False)
# cafe_order("Капучино","великий", 0)

# # Завдання 3

def get_travel_items(
        day: int,
        season = "summer",
        travel_items = ["паспорт", "зарядка", "гроші"],
        more_items = None):

    if season.lower() == "summer":
        more_items = ["сонцезахисний крем", "окуляри"]
    elif season.lower() == "winter":
        more_items = [" шапку", "рукавиці"]
    elif season.lower() == "autumn":
        more_items = [" дощовик"]
    else:
        more_items =[]

    if day > 7:
        more_items.append("додатковий одяг")

    trip_items = travel_items.copy()
    for item in more_items:
        trip_items.append(item)

    return trip_items

final_trip_list_summer = get_travel_items(3)
print(final_trip_list_summer)

final_trip_list_winter = get_travel_items(3, "Winter")
print(final_trip_list_winter)

final_trip_list_autumn = get_travel_items(10, "autumn")
print(final_trip_list_autumn)

# # Завдання 4

def forgotten_trip_items(needed_list: list, have_trip_items: list):
    forgot_items = []
    have_lower = [item.strip().lower() for item in have_trip_items]

    for item in needed_list:
        if item.strip().lower() not in have_lower:
            forgot_items.append(item)

    if len(forgot_items) == 0:
        print("Все готово")
    else:
        print("Не забудьте взять:", forgot_items)


have_items = ["паспорт"]
forgotten_trip_items(final_trip_list_autumn, have_items)

have_items2 = ["паспорт", "зарядка", "гроші", 'сонцезахисний крем', 'окуляри']
forgotten_trip_items(final_trip_list_summer, have_items2)






