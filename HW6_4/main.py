# #Завдання 1
#
# words = input("Введіть слова через пробіл: ")
# count = int(input("Введіть число: "))
#
# words_arr = words.split(" ")
# words_arr.sort()
#
# print(words_arr[:count])

# #Завдання 2
#
# words = input("Введіть слова через пробіл: ")
# words_arr = words.split(" ")
#
# for i in range(len(words_arr)):
#     words_arr[i] = words_arr[i] + "@gmail.com"
#
# print(words_arr)

# #Завдання 3
print("Ви можете надати 5 варіантів відповіді: \n● негативно \n● скоріше негативно \n● нейтрально \n● скоріше позитивно \n● позитивно ")

answers = ["негативно", "скоріше негативно", "нейтрально", "скоріше позитивно", "позитивно"]
answer_count = [0, 0, 0, 0, 0]

while True:
    answer_user = input("Надайте Вашу відповідь: ")

    if answer_user.lower() == "end":
        break

    if answer_user in answers:
        idx = answers.index(answer_user)
        answer_count[idx] += 1
    else:
        print("Невідомий варіант. Спробуйте ще раз або введіть END.")

for i in range(len(answers)):
    print(f"{answer_count[i]} - {answers[i]}")

