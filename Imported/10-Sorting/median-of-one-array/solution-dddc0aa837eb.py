def find_median(marks):
    # Sort the marks in ascending order (using bubble sort)
    n = len(marks)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if marks[j] > marks[j + 1]:
                marks[j], marks[j + 1] = marks[j + 1], marks[j]

    # Calculate the median
    if n % 2 != 0:
        median = marks[n // 2]
    else:
        middle1 = marks[n // 2 - 1]
        middle2 = marks[n // 2]
        median = (middle1 + middle2) / 2

    return median

# Example usage:
marks = [75, 80, 65, 90, 85, 70]
median = find_median(marks)
print("Median marks:", median)
