import random


def generate_random(n: int, seed=None) -> list[int]:
    nums = []

    for i in range(n):
        nums.append(random.Random(seed).randint(0, n))

    return nums


def generate_sorted(n: int, seed=None) -> list[int]:
    return sorted(generate_random(n, seed))


def generate_reverse(n: int, seed=None) -> list[int]:
    return sorted(generate_random(n, seed), reverse=True)


def generate_nearly_sorted(n: int, seed=None) -> list[int]:
    nums = generate_sorted(n, seed)

    for i in range(n // 3):
        first = random.Random(seed).randint(0, n - 1)
        second = random.Random(seed).randint(0, n - 1)
        nums[first], nums[second] = nums[second], nums[first]

    return nums


def generated_duplicates(n: int, seed=None) -> list[int]:
    nums = []

    for i in range(n):
        nums.append(random.Random(seed).randint(0, 3))

    return nums
