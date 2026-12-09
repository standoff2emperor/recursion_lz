def euclid(a, b):
    if b == 0:#проверяет число 0 или нет
        return a
    elif a == 0:#проверяет число 0 или нет
        return b
    elif a > b:#проверяем какое число большее и находим остаток от деления 
        return euclid(b,a % b)
    elif b > a: #проверяем какое число большее и находим остаток от деления
        return euclid(a,b % a)
x = 56
y = 98
result = euclid(x,y)#вывод
print("НОД:", result)
