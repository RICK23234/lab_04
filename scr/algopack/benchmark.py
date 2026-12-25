from time import perf_counter

from .generators import (
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
    generated_duplicates,
)
from .sorting import insertion_sort, quick_sort


def benchmark(seed=None):
    sizes = [100, 1000, 10_000]

    sorts = {
        "insertion": insertion_sort,
        "quick": quick_sort,
    }

    generators = {
        "sorted": generate_sorted,
        "random": generate_random,
        "nearly": generate_nearly_sorted,
        "reverse": generate_reverse,
        "duplicates": generated_duplicates,
    }

    print("| Размер | Генератор  | Сортировка |    Время (с) |")
    print("|--------|------------|------------|--------------|")

    for size in sizes:
        for gen in generators:
            nums = generators[gen](size, seed)

            for sor in sorts:
                count = 0

                for i in range(5):
                    arr = nums.copy()

                    f = perf_counter()
                    sorts[sor](arr)
                    s = perf_counter()

                    count += s - f

                avg = count / 5

                print(f"| {size:6} | {gen:10} | {sor:10} | {avg:12.8f} |")