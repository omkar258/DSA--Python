def create_tuple_list(n):
    # Using list comprehension to create list of tuples
    tuple_list = [(i, i*i) for i in range(1, n+1)]
    return tuple_list

# Take input from the user for the number
n = int(input("Enter a number: "))

# Create a list of tuples with numbers from 1 to the input number
result = create_tuple_list(n)

# Print the resulting list of tuples
print("List of Tuples with number and its square:")
print(result)
