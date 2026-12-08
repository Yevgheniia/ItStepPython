# # Завдання 1
# def quote():
#     print("“Don't let the noise of others' opinions\ndrown out your own inner voice.” \nSteve Job ")
#
# quote()
# quote()
# quote()
from curses.ascii import isdigit, isalpha


# # Завдання 2

# def calculate_delivery(order_price):
#
#     if order_price >= 1000:
#         result = 0
#         return result
#     else:
#         result = 80
#         return result
#
# delivery = calculate_delivery(1500)
# print(delivery)
#
# # Завдання 3
#
def get_positive_number(prompt):
    while True:
        number = int(input(prompt))

        if number >=0:
            return number

        else:
            print("Ви ввелі від'ємне число")
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)
#
# # Завдання 4
# order_cost = get_positive_number("Введіть вартість замовлення: ")
# delivery_cost = calculate_delivery(order_cost)
# print(f"Вартість замовлення складає: {order_cost} грн\nВартість доставки: {delivery_cost} грн")


# # Завдання 5
# def draw_line(line_length, symbol, is_horizontal):
#     if not is_horizontal:
#         for i in range(line_length):
#             print(symbol)
#     else:
#         for i in range(line_length):
#             if i != (line_length-1):
#                 print(symbol, end="")
#             else:
#                 print(symbol)
#
# draw_line(7, "*", True)
# draw_line(5, "|", False)

# # Завдання 6
# def calculate_order_price(ticket_count, ticket_type):
#     ticket_type = ticket_type.lower()
#     if ticket_type == ("vip"):
#         if ticket_count >= 4:
#             order_sum = (VIP_ticket_price * ticket_count) * 0.9
#         else:
#             order_sum = VIP_ticket_price * ticket_count
#     else:
#         if ticket_count >= 4:
#             order_sum = (regular_ticket_price * ticket_count) * 0.9
#         else:
#             order_sum = regular_ticket_price * ticket_count
#     return order_sum
#
# regular_ticket_price = 150
# VIP_ticket_price = 250
#
# while True:
#     command = int(input("Введіть команду: \n1. показати ціни на квитки \n2. купити квитки \n3. вихід \nВаш вибір: "))
#     if command == 3:
#         break
#     elif command == 1:
#         print(f"Вартість квитків: \nVIP: {VIP_ticket_price} грн\nЗвичайний: {regular_ticket_price} грн")
#     elif command == 2:
#         ticket_count_user = get_positive_number("Введіть кількість квитків, яку Ви хочете придбати: ")
#         type_ticket = input("Введіть тип квитка VIP або звичайний: ")
#         order_total = calculate_order_price(ticket_count_user, type_ticket)
#
#         print(f"Вартість замовлення: {order_total} грн")
#     else:
#         print("Ви ввели недійсну команду")
#         continue
# # Завдання 7
def is_password_strong(password):
    count_strong = 0
    if len(password) > 8:
        count_strong += 1
    letters_password = list (password)
    for let in letters_password:
        if isdigit(let):
            count_strong +=1
            break
    for let in letters_password:
        if isalpha(let):
            count_strong +=1
            break
    if count_strong >= 3:
        return True
    else:
        return False

while True:
    password_user = input("Введіть пароль:")
    result = is_password_strong(password_user)
    if result == True:
        print("Пароль надійний")
        break
    else:
        print("Пароль ненадійний")











