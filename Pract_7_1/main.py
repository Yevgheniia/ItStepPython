# # Завдання 1
# def quote():
#     print("“Don't let the noise of others' opinions\ndrown out your own inner voice.” \nSteve Job ")
#
# quote()
# quote()
# quote()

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

# # Завдання 3

def get_positive_number(prompt):
    while True:
        number = int(input(prompt))

        if number >=0:
            return number

        else:
            print("Ви ввелі від'ємне число")
            continue
    pass

age = get_positive_number("Введіть ваш вік: ")
print("Ваш вік:", age)




