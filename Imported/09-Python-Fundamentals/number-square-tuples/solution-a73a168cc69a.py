def create_tuples(n):
    return [(i, i*i) for i in range(1, n+1)]

# Example usage:
n = int(input("Enter a number: "))
result = create_tuples(n)
print("List of tuples:", result)
