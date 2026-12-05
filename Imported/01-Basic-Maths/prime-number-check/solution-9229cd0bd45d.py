def is_prime(n):
    if n <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    elif n <= 3:
        return True   # 2 and 3 are prime
    elif n % 2 == 0 or n % 3 == 0:
        return False  # Numbers divisible by 2 or 3 are not prime

    i = 5
    while i * i <= n:  # Check divisibility up to square root of n
        if n % i == 0 or n % (i + 2) == 0:
            return False  # If divisible by any number in this range, not prime
        i += 6  # Increment by 6, as prime numbers > 3 can be written as 6k ± 1
    return True  # If not divisible by any number in the range, it's prime

# Test the function
num = int(input("Enter a number to check if it's prime: "))
if is_prime(num):
    print(num, "is a prime number.")
else:
    print(num, "is not a prime number.")
