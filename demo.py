import os
import sys


def calculate_total(values):
    total = 0
    unused_value = 42
    for value in values:
        total = total + value
    return total


numbers = [1, 2, 3, 4]
result = calculate_total(numbers)
print("The result is: " + str(result))

if result == None:
    print("No result")
