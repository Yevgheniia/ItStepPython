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
while True:
    command = int(input("1 - додати нового студента \n2 - переглянути всіх студентів \n3 - знайти студента за прізвищем \n4 - додати оцінку студенту \n5 - показати середній бал студента \n6 - видалити студента \n7 - вихід \nВаш вибір:  "))

    if command == 7:
        break

    elif command == 1:
        student_new = []
        name_temp = input("Введіть ім'я студента: ")
        surname_temp = input("Введіть прізвище студента: ")
        old_temp = int(input("Введіть вік студента: "))
        prof_temp = input("Введіть професію студента: ")
        grade_temp = input("введіть оцінки через пробіл")

        grade_arr = grade_temp.split()
        student_new.append(name_temp)
        student_new.append(surname_temp)
        student_new.append(old_temp)
        student_new.append(prof_temp)
        student_new.append(grade_arr)
        students.append(student_new)
    elif command == 2:
        for student in students:
            print(f"Ім'я: {student[0]}")
            print(f"Прізвище: {student[1]}")
            print(f"Вік: {student[2]} років")
            print(f"Спеціалізація: {student[3]}")
            print(f"Оцінки: {', '.join(map(str, student[4]))}")
    elif command == 3:
        surname_find = input("Введіть прізвище студента, якого треба знайти: ")
        for student in students:
            if student[1] == surname_find:
                print(f"Ім'я: {student[0]}")
                print(f"Прізвище: {student[1]}")
                print(f"Вік: {student[2]} років")
                print(f"Спеціалізація: {student[3]}")
                print(f"Оцінки: {', '.join(map(str, student[4]))}")
    elif command == 4:
        for student in students:
            grade_user_temp = int(input("введіть оцінку, яку треба додати"))
            student[4].append(grade_user_temp)
    elif command == 5:
        for student in students:
            sum_grade = 0
            count_grade = 0
            for grade in student[4]:
                sum_grade += grade
                count_grade += 1
            average_grade = sum_grade/count_grade
            print(f"У студента {student[0]} середній бал складає {average_grade}")



