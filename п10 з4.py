total = 0
print("Вводите цены товаров. Для завершения введите 0.")

while True:
    price = int(input("Цена товара: "))
    if price == 0:
        break
    if price < 0:
        print("Ошибка цены")
        continue
    total += price

if total > 1000:
    total *= 0.9
    print(f"Итого к оплате (со скидкой 10%): {total:.2f}")
else:
    print(f"Итого к оплате: {total:.2f}")
