# colors = ["black", "yellow", "blue"]
# print ("Виведіть усі кольори(через цикл) ")
# for color in colors:
#     print(color)
#
# print ("Виведіть кольори які починаються на b ")
# for color in colors:
#     if color[0] == "b":
#         print(color)
#
# print ("Виведіть кольори де більше 5-ти літер ")
# for color in colors:
#     if len(color) > 5:
#         print(color)
#
# print ("Добавте кольори red, green, purple ")
#
# colors.append("red")
# colors.append("green")
# colors.append("purple")
#
# print(colors)
#
# print ("Зробіть усі слова в списку upper ")
#
# for i in range(len(colors)):
#     colors[i] = colors[i].upper()
#
# print(colors)
#
# print ("Видаліть blue")
#
# for i in range(len(colors)- 1, -1, -1):
#     if colors[i].lower() == "blue":
#         colors.pop(i)
#
# print(colors)
#
# print ("Відсортуйте список в алфавітному порядку")
#
# colors.sort()
#
# print(colors)
#
# print ("У списку що вийшов виведіть елементи у форматі")
# count = 0
# for color in colors:
#     count += 1
#     print(count,".",color)

# # Завдання 2
#
# words = input("введіть слова через пропуск")
#
# words_arr = words.split()
#
# for i in range(len(words_arr)):
#     if i != len(words_arr) - 1:
#         words_arr[i] = "**" + words_arr[i] + "**,"
#     else:
#         words_arr[i] = "**" + words_arr[i] + "**"
#
# print(words_arr)

# # Завдання 3

products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

# product = input("Введіть назву товару: ")

# if product in products:
#     ind = products.index(product)
#     price = prices[ind]
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# # Завдання 4


counts = [0] * len(products)
while True:
    command = int(input(f"Введіть номер команди: 1 - додати товар до кошика \n2 - видалити товар з кошика\n3 - вивести загальну ціну\n4 - очистити кошик\n5 - добавити новий товар у магазин\n6 - вихід \nВаш вибір: "))
    if command == 6:
        break
    elif command == 1:
        temp = input("Введіть назву товару, який додати: ")
        if temp in products:
            ind = products.index(temp)
            counts [ind] = int(input("введіть кількість товару "))
    elif command == 2:
        temp_product = input("Введіть назву товару, який Ви хочете видалити: ")
        temp_count = int(input("Введіть кількість, яку треба видалити"))
        if temp_product in products:
            ind = products.index(temp)
            if counts[ind] > temp_count:
                counts[ind] = counts[ind] - temp_count
                print(f"Залишилось товарів {temp_product} в корзині {counts[ind]}")
            elif counts[ind] == temp_count:
                counts[ind] = 0
                print(f"ТОвар {temp_product} видалено")
            else:
                counts[ind] = 0
                print(f"Ви ввелі більше ніж додали в кошик. Товар {temp_product} видалено")

    elif command == 3:
        sum = 0

        for i in range(len(products)):
            sum = sum + prices[i] * counts [i]

        print(f"Загальна сума складає {sum} грн ")

    elif command == 4:

        for i in range(len(counts)):
            counts[i] = 0

    elif command == 5:
        products.append(input("Введіть назву товару: "))
        prices.append(int(input("Введіть вартість товару: ")))
        counts.append(0)
    else:
        print("Ви ввели невірний номер команди. ")
        continue



print(counts)

