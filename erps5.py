grade = int(input("Введите оценку: "))

if grade == 5:
    print("Отлично")
elif grade == 4:
    print("Хорошо")
elif grade == 3:
    print("Удовлетворительно")
elif grade == 2 or 1:
    print("Неудовлетворительно")
else:
    print("Некорректная оценка")