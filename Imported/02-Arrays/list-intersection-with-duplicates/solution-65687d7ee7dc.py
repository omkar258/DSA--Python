def intersection(lst1, lst2):
    return [value for value in lst1 if value in lst2]

# Example usage:
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

intersect = intersection(list1, list2)
print("Intersection of lists:", intersect)
