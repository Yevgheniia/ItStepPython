import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибір випадково слова зі списку
secret_word = random.choice(words)

while True:
    print(secret_word)
    count_corr_letters = 0
    count_corr_letters_corr_place = 0

    word_user = input("Введіть Ваш варіант слова: ")

    letter_user = list(word_user)
    letters_secret_world = list(secret_word)

    if word_user.lower() == "end":
        break
    else:

        for i in range(len(letter_user)):
            if letter_user[i] in letters_secret_world:
                ind = letters_secret_world.index(letter_user[i])
                if i == ind:
                    count_corr_letters_corr_place += 1
                else:
                    count_corr_letters += 1
    if (count_corr_letters + count_corr_letters_corr_place) == len(secret_word):
        print("Ви вгадали слово!")
        break
    else:
        print(f"Ви вгадали літер {count_corr_letters + count_corr_letters_corr_place}, з них на своєму місці {count_corr_letters_corr_place}, не на своєму місці {count_corr_letters}")



