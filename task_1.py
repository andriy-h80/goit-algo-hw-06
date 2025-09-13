
# Порівняйте ефективність алгоритмів пошуку підрядка:
# Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа
# на основі двох текстових файлів.
# Використовуючи timeit, треба виміряти час виконання кожного алгоритму
# для двох видів підрядків: одного, що дійсно існує в тексті,
# та іншого — вигаданого (вибір підрядків за вашим бажанням).
# На основі отриманих даних визначте найшвидший алгоритм для кожного тексту окремо та в цілому.

import timeit
from  typing import Callable

from boyer_moore import boyer_moore_search
from knuth_morris_pratt import kmp_search
from rabin_karp import rabin_karp_search


def read_file(filename, encoding='utf-8'):
    with open(filename, 'r', encoding=encoding) as f:
        return f.read()


def benchmark(func: Callable, text_: str, pattern_: str):
    setup_code = f"from __main__ import {func.__name__}"
    stmt = f"{func.__name__}(text, pattern)"
    return timeit.timeit(stmt=stmt, setup=setup_code, globals={'text': text_, 'pattern': pattern_}, number=10)


if __name__ == '__main__':
    text_1 = read_file('article_1.txt', encoding='cp1251')
    text_2 = read_file('article_2.txt')
    real_pattern_1 = "пошуку вимагає"
    fake_pattern_1 = "мама мила раму"
    real_pattern_2 = "hash map"
    fake_pattern_2 = "котлета на асфальті"


    alg_time_1 = {func.__name__: 0 for func in (boyer_moore_search, kmp_search, rabin_karp_search)}
    results_1 = []

    for pattern in (real_pattern_1, fake_pattern_1):
        for func in (boyer_moore_search, kmp_search, rabin_karp_search):
            position = func(text_1, pattern)
            time = benchmark(func, text_1, pattern)
            found = 'Знайдено' if position != -1 else 'Не знайдено'
            alg_time_1[func.__name__] += time
            results_1.append((func.__name__, pattern, time, found))
    
    fastest_alg_1 = min(alg_time_1, key=alg_time_1.get)

    title = f"{'Алгоритм':<30} | {'Підрядок':<30} | {'Час виконання, сек'} | {'Результат'}"
    print(title)
    print("-" * len(title))
    for result in results_1:
        print(f"{result[0]:<30} | {result[1]:<30} | {result[2]:.16f} | {result[3]}")

    print("-" * len(title))


    alg_time_2 = {func.__name__: 0 for func in (boyer_moore_search, kmp_search, rabin_karp_search)}
    results_2 = []

    for pattern in (real_pattern_2, fake_pattern_2):
        for func in (boyer_moore_search, kmp_search, rabin_karp_search):
            position = func(text_2, pattern)
            time = benchmark(func, text_2, pattern)
            found = 'Знайдено' if position != -1 else 'Не знайдено'
            alg_time_2[func.__name__] += time
            results_2.append((func.__name__, pattern, time, found))

    fastest_alg_2 = min(alg_time_2, key=alg_time_2.get)

    title = f"{'Алгоритм':<30} | {'Підрядок':<30} | {'Час виконання, сек'} | {'Результат'}"
    print(title)
    print("-" * len(title))
    for result in results_2:
        print(f"{result[0]:<30} | {result[1]:<30} | {result[2]:.16f} | {result[3]}")


    total_time = {func.__name__: alg_time_1[func.__name__] + alg_time_2[func.__name__]
        for func in (boyer_moore_search, kmp_search, rabin_karp_search)}

    fastest_overall = min(total_time, key=total_time.get)

  
    with open("results.md", "w", encoding="utf-8") as f:
        f.write("\nСтаття 1\n\n")

        f.write("| Алгоритм             | Підрядок             | Час виконання, сек | Результат     | Найшвидший     |\n")
        f.write("|----------------------|----------------------|--------------------|---------------|----------------|\n")
        for result in results_1:
            fastest_mark = '✅' if result[0] == fastest_alg_1 else '❌'
            f.write(f"| {result[0]:<20} | {result[1]:<20} | {result[2]:.16f} | {result[3]:<13} | {fastest_mark:<13} |\n")
        
        f.write("\nСтаття 2\n\n")  

        f.write("| Алгоритм             | Підрядок             | Час виконання, сек | Результат     | Найшвидший     |\n")
        f.write("|----------------------|----------------------|--------------------|---------------|----------------|\n")
        for result in results_2:
            fastest_mark = '✅' if result[0] == fastest_alg_2 else '❌'
            f.write(f"| {result[0]:<20} | {result[1]:<20} | {result[2]:.16f} | {result[3]:<13} | {fastest_mark:<13} |\n")

        f.write("\n-----\n") 

        f.write("\nВисновки щодо швидкостей алгоритмів:\n")
        f.write(f"Найшвидший алгоритм для Статті 1 (article_1.txt): {fastest_alg_1}\n")
        f.write(f"Найшвидший алгоритм для Статті 2 (article_2.txt): {fastest_alg_2}\n")
        f.write(f"Найшвидший алгоритм в цілому для обох текстів: {fastest_overall}\n")   

    print("Результати збережено у файлі results.md")
