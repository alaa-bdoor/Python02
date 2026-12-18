#!/usr/bin/env python3
number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
result = number1 * number2
print(number1,"*",number2,"=",result)
if result < 0:
    print("negative")
if result > 0:
    print("positive")
else:
    print("the number is result is positive or negative")

