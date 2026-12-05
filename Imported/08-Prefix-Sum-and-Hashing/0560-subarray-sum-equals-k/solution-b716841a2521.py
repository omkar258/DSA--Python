def subarray_sum(nums, target):
    prefix = 0
    count = 0
    freq = {0: 1}

    for num in nums:
        prefix += num

        needed = prefix - target

        if needed in freq:
            count += freq[needed]

        freq[prefix] = freq.get(prefix, 0) + 1

    return count
