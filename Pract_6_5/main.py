# # Завдання 1
# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
# for i in range(len(bad_names)):
#     bad_names[i] = bad_names[i].lower()
#
# for i in range(len(bad_names)):
#     bad_names[i] = " ".join(bad_names[i].split())
#
# for i in range(len(bad_names)):
#     bad_names[i] = bad_names[i].title()
#
# print(bad_names)
from curses.ascii import isdigit
from os import name

from lesson14.main import command

# # Завдання 2
#
# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
# norm_password = []
#
# for i in range(len(bad_passwords)):
#
#     bad_passwords[i] = bad_passwords[i].replace(" ","")
#     bad_passwords[i] = bad_passwords[i].replace("-", "")
# for password in bad_passwords:
#
#     if len(password) != 16:
#         bad_passwords.remove(password)
#
# for password in bad_passwords:
#     if  not password.isdigit():
#         bad_passwords.remove(password)
#
# for password in bad_passwords:
#     password_arr = list(password)
#     for i in range(len(password_arr)):
#         if i > 3 and i < 12:
#             password_arr[i] = "*"
#     temp = "".join(password_arr)
#     norm_password.append(temp)
#
# print(norm_password)

# # Завдання 3

students =[["Anna", "Petrova", 25, "manager", [12, 10, 9] ],["Petro", "Ivanov", 23, "IT", [11, 4, 7] ],["Olena", "Mihajlenko", 22, "doctor", [10, 8, 10] ]]
command = int(input(1. додати нового студента 2. переглянути всіх студентів 3. знайти студента за прізвищем 4. додати оцінку студенту 5. показати середній бал студента 6. видалити студента 7. вихід ))