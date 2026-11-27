n = int(input())  # вводим число 1
m = int(input())  # вводим число 2

# Разбиваем число на элементы
a = n // 10
b = n % 10
c = m // 10
d = m % 10

# Упорядочиваем a, b, c по возрастанию (метод пузырька)
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if c > d:
    c, d = d, c
if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a

sum_num = (b + c) % 10
magic_num = d * 100 + sum_num * 10 + a
print(magic_num)
