# # Завдання 1
#
# word = input("Введіть слово: ")
# index = int(input("Введіть індекс: "))
#
# result = word[:index] + "*" + word[index+1:]
#
# print(result)

# # Завдання 2

# word = input("Введіть слово: ")
#
# result = word[0].upper() + word[1:-1] + word[-1].upper()
#
# print(result)

# # Завдання 3

words = []

while True:
    word = input("Введіть слово: ")

    if word == "END":
        break
    if word[0].lower() == word[-1].lower():
        words.append(word)

print(words)