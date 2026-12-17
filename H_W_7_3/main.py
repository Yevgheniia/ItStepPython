# #Завдання 1
# def name_student (name="Євгенія"):
#     print("You are welcome,",name)
#
# name_student("Anna")

# #Завдання 2

# def calc (num1:float, num2:float, type_operation="add"):
#     if type_operation.lower() == "add":
#         return num1 + num2
#     elif type_operation.lower() == "diff":
#         return num1 - num2
#     elif type_operation.lower() == "mult":
#         return num1 * num2
#     else:
#         return None
#
# command = input("Введіть операцію: додати - add, ризніця - diff, добуток чисел - mult \nВаш вибір: ")
# num_user_1 = float(input("Введіть перше число: "))
# num_user_2 = float(input("Введіть друге число: "))
# result = calc(num_user_1,num_user_2,command)
# if result == None:
#     print("Помилка вводу операції")
# else:
#     print("Результат: ", result)

# #Завдання 3
def inv_guests (holiday:str, list_guest = []):
    if len(list_guest) != 0:
        for guest in list_guest:
            print(guest,", you are invited to ",holiday)
    else:
        print("No guests")

list_guest_user = ["Anna", "Mark", "Emma"]
inv_guests("New Year", list_guest_user)
inv_guests("X-mas")


