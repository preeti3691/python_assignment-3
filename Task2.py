#Using the Math Module for Calculations
import math
def square_root(num):
    return math.sqrt(num)
def natural_log(num):
    return math.log(num)
def sine_number(num):
    return math.sin(math.radians(num))
try:
    num = float(input("Enter a number: "))
    if num < 0:
        print("square root and logarithm not defined for negative numbers")
    else:
        sqrt_value=square_root(num)
        print(f"square root : {sqrt_value}")
        log_value_=natural_log(num)
        print(f"logarithm : {log_value_}")
        sine_value= sine_number(num)
        print(f"sine : {sine_value}")
except ValueError:
    print("Please enter a valid number")