num = int(input("Введите целое число:"))
remainder = num % 3

if remainder == 0:
    print("Делится на 3")
elif remainder == 1:
    print("Остаток 1")
else:
    print("Остаток 2")