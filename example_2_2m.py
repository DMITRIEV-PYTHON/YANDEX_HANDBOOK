number_1 = int(input("Введите первое число: "))
number_2 = int(input("Введите второе число: "))
number_3 = int(input("Введите третье число: "))
# волшебное число
if (
        (number_1 // 10 == number_2 // 10 == number_3 // 10)
):
    print(f"Это число {number_1 // 10}")
elif (
        (number_1 % 10 == number_2 % 10 == number_3 % 10)
):
    print(f"Это число {number_1 % 10}")
else:
    print("Волшебного числа нет")

