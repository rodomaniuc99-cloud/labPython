#Задача 1: Сумма первых N натуральных чисел
n = int(input().strip())
suma = 0
for i in range(1, n + 1):
    suma += i
print(suma)