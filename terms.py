def terms(n, max_val=None):
    if max_val is None:
        max_val = n
    if n == 0:
        return [[]]
    if n < 0:
        return []
    result = []
    for i in range(min(n, max_val), 0, -1):
        tail = terms(n - i, i)
        for p in tail:
            result.append([i] + p)
    return result
x = int(input("Введите число: "))
ans = terms(x)
print("Результат:", ans)
