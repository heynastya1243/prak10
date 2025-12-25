first = int(input("Введите первое число: "))

while True:
    second = int(input("Введите второе число: "))
    if second > first:
        break
    else:
        print("Ошибка. Введите второе число заново")

while True:
    third = int(input("Введите третье число: "))
    if third > second:
        break
    else:
        print("Ошибка. Введите третье число заново")

print("Последовательность принята")
