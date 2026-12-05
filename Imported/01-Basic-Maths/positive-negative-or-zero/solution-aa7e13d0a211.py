def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

# Test the function
num = float(input("Enter a number: "))
print("The number is", check_number(num))
