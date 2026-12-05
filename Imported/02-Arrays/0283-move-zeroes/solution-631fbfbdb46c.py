def move_zeroes(nums):
    insert_pos = 0

    # Place non-zero elements at the front
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[insert_pos] = nums[i]
            insert_pos += 1

    # Fill remaining positions with zero
    while insert_pos < len(nums):
        nums[insert_pos] = 0
        insert_pos += 1

    return nums
