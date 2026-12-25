from algopack.generators import (
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
    generated_duplicates,
)


def test_size():
    generators = [
        generate_random,
        generate_sorted,
        generate_reverse,
        generate_nearly_sorted,
        generated_duplicates
    ]

    for generator in generators:
        assert len(generator(100)) == 100
        assert len(generator(1)) == 1
        assert generator(0) == []


def test_same_seed():
    generators = [
        generate_random,
        generate_sorted,
        generate_reverse,
        generate_nearly_sorted,
        generated_duplicates,
    ]

    for generator in generators:
        assert generator(100, seed=10) == generator(100, seed=10)


def test_different_seed():
    first = generate_random(100, seed=10)
    second = generate_random(100, seed=20)

    assert first != second


def test_sorted():
    nums = generate_sorted(100)

    assert nums == sorted(nums)


def test_reversed():
    nums = generate_reverse(100)

    assert nums == sorted(nums, reverse=True)


def test_duplicates():
    nums = generated_duplicates(100)

    assert len(set(nums)) < len(nums)
