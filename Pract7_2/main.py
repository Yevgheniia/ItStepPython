# # Завдання 1

# def show_list(my_list, phrase):
#     if len(my_list) == 0:
#         print("Список порожній")
#     else:
#         print(phrase)
#         for item in my_list:
#             print("    " + item)
#
# # приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")

# # Завдання 2

# def find_names(names, letter):
#     correct_names = []
#
#     for name in names:
#         if name[0] == letter:
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "А" )
#
# print(filtered_names)


# # Завдання 3

# def delete_element(my_list, element):
#     if element in my_list:
#         my_list.remove(element)
#
#
# names = ["Anna", "Petro", "Olena", "Andriy"]
#
# delete_element(names, "Petro")
#
# print(names)

# # Завдання 4-5

def show_playlist(playlist, phrase):
    if len(playlist) == 0:
        print("Плейлист порожній")
    else:
        print(phrase)
        for song in playlist:
            print("    " + song)


def get_song():
    song = input("Введіть назву пісні: ")
    return song.lower()


def add_song(playlist):
    song = get_song()

    if song in playlist:
        print("Така пісня вже є в плейлисті")
    else:
        playlist.append(song)
        print("Пісню додано")

def delete_song(playlist):
    song = get_song()

    if song in playlist:
        playlist.remove(song)
        print("Пісню видалено")
    else:
        print("Такої пісні немає в плейлисті")
def find_song(playlist):
    part = input("Введіть частину назви пісні: ").lower()

    found_songs = []

    for song in playlist:
        if part in song:
            found_songs.append(song)

    if len(found_songs) == 0:
        print("Пісень не знайдено")
    else:
        show_playlist(found_songs, "Знайдені пісні:")
def shuffle_playlist(playlist):
    random.shuffle(playlist)
    print("Плейлист перемішано")

def show_sorted_playlist(playlist):
    sorted_playlist = sorted(playlist)
    show_playlist(sorted_playlist, "Плейлист за алфавітом:")

playlist = ["believer", "shape of you", "perfect", "flowers"]

while True:
    print("\n1 - Показати плейлист")
    print("2 - Додати пісню")
    print("3 - Видалити пісню")
    print("4 - Знайти пісню")
    print("5 - Перемішати плейлист")
    print("6 - Вихід")
    print("7 - Показати плейлист за алфавітом")
    choice = input("\nВаш вибір: ")

    if choice == "1":
        show_playlist(playlist, "Ваш плейлист:")

    elif choice == "2":
        add_song(playlist)

    elif choice == "3":
        delete_song(playlist)

    elif choice == "4":
        find_song(playlist)

    elif choice == "5":
        shuffle_playlist(playlist)

    elif choice == "6":
        break

    elif choice == "7":
        show_sorted_playlist(playlist)

    else:
        print("Невірна команда")

