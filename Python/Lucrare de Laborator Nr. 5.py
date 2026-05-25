#----------------------------------------
#PROBLEMA 1: Suma a două numere
#----------------------------------------
def add_numbers(a: int, b: int) -> int:
    """Принимает два целых числа и возвращает их сумму.

    :param a: Первое целое число
    :param b: Второе целое число
    :return: Сумма чисел a и b
    """
    return a + b

# Пример использования:
result = add_numbers(2, 3)
print("Output:", result)  # Результат: 5
#----------------------------------------
#PROBLEMA 2: Verificare număr par
#----------------------------------------
def is_even(n: int) -> bool:
    """Принимает целое число и возвращает True, если оно четное, иначе False.

    :param n: Целое число для проверки
    :return: True, если n четное, иначе False
    """
    return n % 2 == 0

# Пример использования:
print("Output:", is_even(4))  # Результат: True
print("Output:", is_even(5))  # Результат: False
#----------------------------------------
#PROBLEMA 3: Calcul factorial iterativ
#----------------------------------------
def factorial_iterative(n: int) -> int:
    """Принимает неотрицательное целое число и возвращает его факториал, используя итеративный подход.

    :param n: Неотрицательное целое число
    :return: Факториал числа n
    """
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Пример использования:
print("Output:", factorial_iterative(5))  # Результат: 120
#----------------------------------------
#PROBLEMA 4: Maxim din trei numere
#----------------------------------------
def max_of_three(a: int, b: int, c: int) -> int:
    """Принимает три целых числа и возвращает максимальное из них.

    Логика реализована вручную через последовательные сравнения.
    """
    # Предполагаем, что первое число является максимальным
    current_max = a
    
    # Сравниваем со вторым числом
    if b > current_max:
        current_max = b
        
    # Сравниваем с третьим числом
    if c > current_max:
        current_max = c
        
    return current_max

# Пример использования с именованными (ключевыми) параметрами:
result = max_of_three(a=10, b=25, c=15)
print("Output:", result)  # Результат: 25
#----------------------------------------
#PROBLEMA 5: Conversie temperatură
#----------------------------------------
def convert_temp(temp: float, scale: str = "C_to_F") -> float:
    """Конвертирует температуру между шкалами Цельсия и Фаренгейта.

    :param temp: Значение температуры (число с плавающей точкой)
    :param scale: Направление конвертации ("C_to_F" или "F_to_C")
    :return: Конвертированное значение или None, если указана неверная шкала
    """
    if scale == "C_to_F":
        return (temp * 9 / 5) + 32
    elif scale == "F_to_C":
        return (temp - 32) * 5 / 9
    
    # Возвращаем None, если передан некорректный параметр scale
    return None

# Примеры использования:
# 1. С использованием значения по умолчанию (Celsius в Fahrenheit)
print("Output 1:", convert_temp(100))               # Результат: 212.0

# 2. Перевод из Fahrenheit в Celsius
print("Output 2:", convert_temp(32, "F_to_C"))      # Результат: 0.0

# 3. Пример с невалидным параметром scale
print("Output 3:", convert_temp(100, "Kelvin"))     # Результат: None
#----------------------------------------
#PROBLEMA 6: Număr variabil de argumente
#----------------------------------------
def sum_all(*args: int) -> int:
    """Принимает переменное количество целых чисел и возвращает их сумму.

    :param args: Переменное количество целых чисел
    :return: Сумма всех переданных чисел
    """
    return sum(args)
# Пример использования:
print("Output:", sum_all(1, 2, 3, 4))  # Результат: 10
print("Output:", sum_all(5, 10))       # Результат: 15
#----------------------------------------
#PROBLEMA 7: Funcție cu kwargs
#Создайте функцию, которая принимает имя, фамилию и любую другую информацию о человеке, возвращая словарь с полным профилем.
#----------------------------------------

def create_profile(**kwargs):
    """Создает словарь с полным профилем человека.

    :param kwargs: Произвольное количество именованных аргументов
    :return: Словарь с полным профилем
    """
    return kwargs

# Пример использования:
profile = create_profile(name="Иван", surname="Иванов", age=30, city="Москва")
print("Output:", profile)  # Результат: {'name': 'Иван', 'surname': 'Иванов', 'age': 30, 'city': 'Москва'}
