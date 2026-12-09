def is_perfect_number(n, d=1, s=0): # n - число, d - делитель, s - сумма
    if n <= 1: # отрицательные ноль и единица не подходят
        return False # сразу возвращаем ложь
    if d >= n: # если делитель дорос до самого числа
        if s == n: # сравниваем накопленную сумму с числом
            return True # если совпали число совершенное
        else: 
            return False 
    ost = n % d # находим остаток от деления
    if ost == 0: # если остаток равен нулю, то d - делитель
        s = s + d # добавляем этот делитель в общую сумму
    next_d = d + 1 # берем следующий делитель для проверки
    return is_perfect_number(n, next_d, s) # вызываем функцию заново
print(is_perfect_number(6)) 
print(is_perfect_number(28))
print(is_perfect_number(12)) 
