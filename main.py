"""
Линейный поиск и сложности алгоритмов
"""

import random
import timeit

# Алгоритм линейного поиска
def search(arr, key):
    for index, value in enumerate(arr):
        if value == key:
            return index
    return -1

# Список случайных значений
def array(a):
    arr = [random.randint(0, 100) for i in range(a)]
    return arr

s10 = """def main():
        print(search(array(10), 23))
    """
s100 = """def main():
        print(search(array(100), 23))
    """
s1000 = """def main():
        print(search(array(1000), 23))
    """

print(timeit.timeit(stmt=s10, number=100))     #Время выполнения алгоритмов с 10 значениями
print(timeit.timeit(stmt=s100, number=100))    #Время выполнения алгоритмов с 100 значениями
print(timeit.timeit(stmt=s1000, number=100))   #Время выполнения алгоритмов с 1000 значениями

"""
линейный поиск не подходит для больших массивов данных, 
так как в худшем случае придётся проверить все элементы

Линейный поиск не требует дополнительной памяти
"""