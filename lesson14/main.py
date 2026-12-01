colors = ["black", "yellow", "blue"]
print ("Виведіть усі кольори(через цикл) ")
for color in colors:
    print(color)

print ("Виведіть кольори які починаються на b ")
for color in colors:
    if color[0] == "b":
        print(color)

print ("Виведіть кольори де більше 5-ти літер ")
for color in colors:
    if len(color) > 5:
        print(color)

print ("Добавте кольори red, green, purple ")

colors.append("red")
colors.append("green")
colors.append("purple")

print(colors)

print ("Зробіть усі слова в списку upper ")

for i in range(len(colors)):
    colors[i] = colors[i].upper()

print(colors)

print ("Видаліть blue")

for i in range(len(colors)- 1, -1, -1):
    if colors[i].lower() == "blue":
        colors.pop(i)

print(colors)

print ("Відсортуйте список в алфавітному порядку")

colors.sort()

print(colors)

print ("У списку що вийшов виведіть елементи у форматі")
count = 0
for color in colors:
    count += 1
    print(count,".",color)


