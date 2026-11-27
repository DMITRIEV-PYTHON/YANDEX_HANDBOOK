a = float(input())
b = float(input())
c = float(input())

if a == 0 and b == 0 and c == 0:
    print("Infinite solutions")
elif a == 0 and b == 0:
    print("No solution")
elif a == 0:
    x = -c / b
    print(f"{x:.2f}")
else:
    d = b ** 2 - 4 * a * c
    if d < 0:
        print("No solution")
    elif d == 0:
        x = -b / (2 * a)
        print(f"{x:.2f}")
    else:
        x1 = (-b - d ** 0.5) / (2 * a)
        x2 = (-b + d ** 0.5) / (2 * a)
        # Выводим корни уравнения по возрастанию, порядок до сотых
        print(f"{min(x1, x2):.2f} {max(x1, x2):.2f}")
