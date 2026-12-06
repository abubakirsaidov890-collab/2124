
summa = int(input("Введите сумму покупки: "))
card = input("Есть карта лояльности? (да/нет): ")

if summa > 500000 or (card == "да" and summa > 200000):
    print("Скидка есть")
else:
    print("Скидки нет")

