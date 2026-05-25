#Problema 1: Сумма элементов списка
#Вычислите сумму всех элементов списка без использования функции sum().
def calculate_sum(numbers_list):
    total_sum = 0
    for number in numbers_list:
        total_sum += number
    return total_sum

print("Problema 1: Сумма элементов списка:", calculate_sum([1, 2, 3, 4, 5])) 
print("Problema 1: Сумма элементов списка:", calculate_sum([10, -5, 3]))   

#_____________________________________________________________________________________________________________________
#Problema 2: Максимальный элемент и его индекс
#Найдите максимальное значение в списке и все позиции, где оно встречается.
def find_max_and_indices(numbers_list):
    # Если список пустой, возвращаем None или пустой результат
    if not numbers_list:
        return (None, [])
    
    # Инициализируем максимум первым элементом
    max_val = numbers_list[0]
    indices = [0]
    
    # Перебираем список, начиная со второго элемента
    for index in range(1, len(numbers_list)):
        current_val = numbers_list[index]
        
        if current_val > max_val:
            # Найдено новое максимальное значение
            max_val = current_val
            indices = [index] # Сбрасываем список и добавляем новый индекс
        elif current_val == max_val:
            # Найдено дублирующееся максимальное значение
            indices.append(index) # Добавляем индекс в существующий список
            
    return (max_val, indices)

print("Problema 2: Максимальный элемент и его индекс:", find_max_and_indices([3, 7, 2, 7, 1])) 
print("Problema 2: Максимальный элемент и его индекс:", find_max_and_indices([5, 5, 5]))        
print("Problema 2: Максимальный элемент и его индекс:", find_max_and_indices([]))               

#_____________________________________________________________________________________________________________________
#Problema 3: Inversarea Listei
#Измените порядок элементов в списке без использования slice[::-1] и без функции reverse().
def reverse_list(input_list):
    reversed_list = []
    for i in range(len(input_list) - 1, -1, -1):
        reversed_list.append(input_list[i])
    return reversed_list
print("Problema 3: Inversarea Listei:", reverse_list([1, 2, 3, 4]))  
print("Problema 3: Inversarea Listei:", reverse_list(['a', 'b', 'c'])) 
print("Problema 3: Inversarea Listei:", reverse_list([]))

#_____________________________________________________________________________________________________________________
#Problema 4: 4: Eliminare Duplicate
#Создайте новый список с уникальными элементами, сохранив порядок их первого появления.
def remove_duplicates(input_list):
    unique_list = []
    seen = set()  # Множество для отслеживания уже встреченных элементов
    for item in input_list:
        if item not in seen:
            unique_list.append(item)  # Добавляем уникальный элемент в новый список
            seen.add(item)  # Добавляем элемент в множество
    return unique_list
print("Problema 4: Eliminare Duplicate:", remove_duplicates([1, 2, 3, 2, 4, 1]))  
print("Problema 4: Eliminare Duplicate:", remove_duplicates(['a', 'b', 'c', 'b', 'a'])) 
print("Problema 4: Eliminare Duplicate:", remove_duplicates([]))

#_____________________________________________________________________________________________________________________
#Problema 5: Frecvența
#Подсчитайте, сколько раз каждый элемент встречается в списке.
def count_frequencies(input_list):
    frequency_dict = {}
    for item in input_list:
        if item in frequency_dict:
            frequency_dict[item] += 1  # Увеличиваем счетчик для существующего элемента
        else:
            frequency_dict[item] = 1   # Инициализируем счетчик для нового элемента
    return frequency_dict

print("Problema 5: Frecvența:", count_frequencies([1, 2, 3, 2, 4, 1]))  
print("Problema 5: Frecvența:", count_frequencies(['a', 'b', 'c', 'b', 'a'])) 
print("Problema 5: Frecvența:", count_frequencies([]))

#_____________________________________________________________________________________________________________________
#Problema 6: Пересечение и объединение списков
#Даны два списка. Найдите общие элементы (пересечение) и все уникальные элементы (объединение).
def find_intersection_and_union(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    
    intersection = list(set1 & set2)
    union = list(set1 | set2)
    
    return intersection, union

print("Problema 6: Пересечение и объединение списков:", find_intersection_and_union([1, 2, 3, 4], [3, 4, 5, 6]))  
print("Problema 6: Пересечение и объединение списков:", find_intersection_and_union(['a', 'b', 'c'], ['b', 'c', 'd'])) 
print("Problema 6: Пересечение и объединение списков:", find_intersection_and_union([], []))

#_____________________________________________________________________________________________________________________
#Problema 7: Телефонная книга
#Реализуйте простую телефонную книгу с базовыми операциями.
#Входные данные: Список кортежей (имя, телефон) и имя для поиска.
#Выходные данные: Номер телефона или "Не найдено".
# --- БАЗОВОЕ РЕШЕНИЕ ---
def find_phone_linear(phonebook_list, name_to_find):
    for name, phone in phonebook_list:
        if name == name_to_find:
            return phone
    return "Not found"


# --- БОНУСНОЕ РЕШЕНИЕ: Поиск в словаре за O(1) ---
def find_phone_fast(phonebook_list, name_to_find):
    # Трансформируем список туплов в словарь
    phonebook_dict = dict(phonebook_list)
    
    # Ищем имя за O(1). Если имени нет, метод .get() вернет "Not found"
    return phonebook_dict.get(name_to_find, "Not found")


# Примеры использования:
agenda = [("Ana", "0712345678"), ("Ion", "0723456789")]

# Проверка базового метода
print("Линейный поиск (Ion):", find_phone_linear(agenda, "Ion"))       # "0723456789"
print("Линейный поиск (Maria):", find_phone_linear(agenda, "Maria"))   # "Not found"

# Проверка бонусного метода O(1)
print("Быстрый поиск O(1) (Ion):", find_phone_fast(agenda, "Ion"))     # "0723456789"
print("Быстрый поиск O(1) (Maria):", find_phone_fast(agenda, "Maria")) # "Not found"
