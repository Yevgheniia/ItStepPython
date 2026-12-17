def show_options():
    print("\n1. Показати всі витрати")
    print("2. Додати нову витрату")
    print("3. Показати найбільшу витрату")
    print("4. Показати відсоток витрат більших за певне число")
    print("5. Вихід")



def get_positive_number():
    number = float(input("Введіть додатне число: "))

    while number <= 0:
        print("Число повинно бути додатним")
        number = float(input("Введіть додатне число: "))

    return number


def show_expenses(expenses):
    if len(expenses) == 0:
        print("Список витрат порожній")
    else:
        for expense in expenses:
            print(expense)


def add_expense(expenses):
    expense = get_positive_number()
    expenses.append(expense)
    print("Витрату додано")


def show_max_expense(expenses):
    if len(expenses) == 0:
        print("Список витрат порожній")
    else:
        print("Найбільша витрата:", max(expenses))


def show_percentage(expenses):
    if len(expenses) == 0:
        print("Список витрат порожній")
    else:
        number = get_positive_number()
        count = 0

        for expense in expenses:
            if expense > number:
                count += 1

        percentage = count / len(expenses) * 100

        print("Відсоток витрат:", percentage, "%")


expenses = []

while True:
    show_options()

    choice = input("Ваш вибір ")

    if choice == "1":
        show_expenses(expenses)

    elif choice == "2":
        add_expense(expenses)

    elif choice == "3":
        show_max_expense(expenses)

    elif choice == "4":
        show_percentage(expenses)

    elif choice == "5":
        break

    else:
        print("Невірна команда")