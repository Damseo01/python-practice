def binary_search(nums, target):
    low = 0
    high = len(nums) - 1
    result = -1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if nums[mid] == target:
            result = mid
            high = mid - 1

        elif nums[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return result, comparisons
def occurrence(numbers, target):
    frequency = {}

    if numbers == []:
        return -1, 0

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    if target not in frequency:
        return -1, 0

    return target, frequency[target]