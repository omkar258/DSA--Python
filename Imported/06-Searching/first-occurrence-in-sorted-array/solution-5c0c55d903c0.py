def first_occurrence(nums, target):
    left = 0
    right = len(nums) - 1
    answer = -1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            answer = mid
            right = mid - 1       # keep searching left

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return answer
