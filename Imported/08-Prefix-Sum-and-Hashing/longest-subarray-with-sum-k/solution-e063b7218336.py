def longest_Subarray(nums, k):
    prefix_sum = 0
    max_len = 0
    first_index = {0: -1}

    for i, num in enumerate(nums):
        prefix_sum += num
        needed = prefix_sum - k

        if needed in first_index:
            length = i - first_index[needed]
            max_len = max(length, max_len)

        if prefix_sum not in first_index:
            first_index[prefix_sum] = i

    return max_len
