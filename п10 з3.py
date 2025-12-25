max_num = 0
print("Вводите натуральные числа. Для завершения введите 0.")

while True:
    num = int(input("Введите число: "))
    if num == 0:
        break
    if num > max_num:
        max_num = num

print(f"Самое большое число: {max_num}")
