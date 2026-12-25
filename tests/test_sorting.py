from algopack.sorting import insertion_sort, quick_sort


def test_empty():
    for sort in [insertion_sort, quick_sort]:
        nums = []

        sort(nums)

        assert nums == []


def test_single():
    for sort in [insertion_sort, quick_sort]:
        nums = [5]

        sort(nums)

        assert nums == [5]


def test_sorted():
    for sort in [insertion_sort, quick_sort]:
        nums = [1, 2, 3, 4]

        sort(nums)

        assert nums == [1, 2, 3, 4]


def test_reversed():
    for sort in [insertion_sort, quick_sort]:
        nums = [4, 3, 2, 1]

        sort(nums)

        assert nums == [1, 2, 3, 4]


def test_duplicates():
    for sort in [insertion_sort, quick_sort]:
        nums = [3, 1, 3, 2, 1]

        sort(nums)

        assert nums == [1, 1, 2, 3, 3]


def test_negative():
    for sort in [insertion_sort, quick_sort]:
        nums = [3, -5, 0, -2]

        sort(nums)

        assert nums == [-5, -2, 0, 3]
