my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

all_products = my_list + friend_list

print(all_products)

unique_products = my_list.copy()

for product in friend_list:
    if product not in unique_products:
        unique_products.append(product)

print(unique_products)

duplicate_products = []

for product in my_list:
    if product in friend_list:
        duplicate_products.append(product)

print(duplicate_products)

different_products = []

for product in my_list:
    if product not in friend_list:
        different_products.append(product)

print(different_products)