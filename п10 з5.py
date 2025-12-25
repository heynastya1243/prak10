balance = 1000
print(f"Начальный баланс: {balance} руб")

while True:
    print("Меню:")
    print("1. Узнать баланс")
    print("2. Снять 100 руб")
    print("3. Положить 100 руб")
    print("4. Выход")

    choice = int(input("Выберите действие (1–4): "))

    if choice == 1:
        print(f"Баланс: {balance} руб")
    elif choice == 2:
        if balance >= 100:
            balance -= 100
            print("Снято 100 руб")
        else:
            print("Недостаточно средств")
    elif choice == 3:
        balance += 100
        print("Положено 100 руб")
    elif choice == 4:
        print("До свидания")
        break
    else:
        print("Неверная команда. Введите число от 1 до 4.")
