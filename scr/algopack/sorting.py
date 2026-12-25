def insertion_sort(nums: list[int]) -> list[int]:
    for i in range(1, len(nums)):
        j = i

        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j = j - 1

    return nums


def quick_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums

    pivot = nums[len(nums) // 2]
    less, greater, equally = [], [], []
    for num in nums:
        if num > pivot:
            greater.append(num)
        elif num < pivot:
            less.append(num)
        else:
            equally.append(num)

    nums[:] = quick_sort(less) + equally + quick_sort(greater)

    return nums
