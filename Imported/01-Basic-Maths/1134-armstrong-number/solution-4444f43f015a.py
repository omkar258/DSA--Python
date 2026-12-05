def is_armstrong_number(num):
    # Convert the number to a string to iterate through its digits
    num_str = str(num)
    # Get the number of digits
    num_digits = len(num_str)
    # Calculate the sum of the cubes of each digit
    armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
    # Check if the sum equals the original number
    return armstrong_sum == num

# Test the function
number = int(input("Enter a number to check if it's an Armstrong number: "))
if is_armstrong_number(number):
    print(number, "is an Armstrong number.")
else:
    print(number, "is not an Armstrong number.")
