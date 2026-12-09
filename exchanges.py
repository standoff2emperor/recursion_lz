def first_elem(elem, perms): # функция ставит элемент в начало каждой перестановки
    if len(perms) == 0: # если список пустой то выходим возвращаем пустой список
        return [] 
    return [[elem] + perms[0]] + first_elem(elem, perms[1:]) # берем первый вариант и идем дальше по списку
def permutations(nums, i=0): # главная функция перестановок где i это индекс
    if len(nums) == 0: # если список пустой возвращаем список с пустым списком
        return [[]] 
    if i == len(nums): # если дошли до конца списка заканчиваем перебор
        return [] 
    rest = nums[:i] + nums[i+1:] # делаем список без элемента с индексом 
    sub_perms = permutations(rest) # ищем перестановки для остальных элементов списка
    return first_elem(nums[i], sub_perms) + permutations(nums, i + 1) # склеиваем ответы и берем следующий индекс
print(permutations([1, 2, 3, 4, 5, 6, 7])) # вывод
