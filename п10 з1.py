print("Введите пин-код:")
while True:
    pin = int(input())
    if pin == 4590:
        print("Доступ разрешен")
        break
    else:
        print("Ошибка. Попробуйте еще раз")