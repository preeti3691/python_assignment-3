# Calculate Factorial Using a Function
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
try:
    Num_find_factorial = int(input("Enter the number to find factorial: "))
    factorial_of_number = factorial(Num_find_factorial)
    print(f"Factorial of {Num_find_factorial} is {factorial_of_number}")

except ValueError:
    print("please enter a positive integer")