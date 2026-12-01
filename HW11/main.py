# #Завдання 1
#
# text = input("Введіть рядок англійською мовою: ")
#
# count = 0
# for letter in text:
#     if "a" in letter or "e" in letter or "i" in letter or "o" in letter or "u" in letter:
#         count += 1
#
# print(f"Кількість голосних літер: {count}")

# #Завдання 2
# text = input("Введіть текст: ")
#
# while True:
#     word = input("Введіть слово: ")
#     if word == "EXIT":
#         break
#     text = text.replace(word, word.upper())
#
# print(text)

# #Завдання 3

text = input("Введіть текст: ")

sentences = text.count(".") + text.count("?") + text.count("!")

print("Кількість речень:", sentences)