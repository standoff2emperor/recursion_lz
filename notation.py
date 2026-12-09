def notation(num, base):
    elements = "0123456789ABCDEF"  # все возможные цифры и буквы для систем до 16
    if num < 0:  # на всякий случай если число отрицательное
        return "-" + notation(-num, base)
    if num < base:  # условие выхода из рекурсии
        return elements[num]
    else:
        return (notation(num // base, base) + elements[num % base])  # делим и склеиваем остатки с конца
print(notation(255, 16))  
print(notation(255, 2))  