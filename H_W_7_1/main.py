# # Завдання 1
# def show_quote():
#     print("Don't compare yourself with anyone in this world...")
#     print("if you do so, you are insulting yourself.")
#     print("Bill Gates")


show_quote()
# # Завдання 2
# def draw_square(size, symbol, is_full):
#     for i in range(size):
#         if is_full:
#             print(symbol * size)
#         else:
#             if i == 0 or i == size - 1:
#                 print(symbol * size)
#             else:
#                 print(symbol + " " * (size - 2) + symbol)
#
#
# draw_square(5, "*", True)
# draw_square(5, "*", False)

# # Завдання 3

def show_menu():
    print("\nМеню кав'ярні:")
    print("1. Еспресо - 60 грн")
    print("2. Американо - 75 грн")
    print("3. Капучино - 90 грн")
    print("4. Латте - 100 грн")


def calculate_price(count, coffee):
    if coffee == "еспресо":
        return count * 60
    elif coffee == "американо":
        return count * 75
    elif coffee == "капучино":
        return count * 90
    elif coffee == "латте":
        return count * 100
    else:
        return 0


while True:
    print("\n1. Показати меню")
    print("2. Замовити каву")
    print("3. Вихід")

    choice = input("Оберіть дію: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        show_menu()

        coffee = input("Введіть назву кави: ").lower()
        count = int(input("Введіть кількість чашок: "))

        price = calculate_price(count, coffee)

        if price == 0:
            print("Такої кави немає в меню")
        else:
            print("Вартість замовлення:", price, "грн")

    elif choice == "3":
        break

    else:
        print("Невірна команда")