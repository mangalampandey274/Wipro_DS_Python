#Assignment 3: Given two non-negative values, print true if they have the same last digit

num1 = int(input("Enter the first non-negative number: "))
num2 = int(input("Enter the second non-negative number: "))

if num1 % 10 == num2 % 10:
    print("True")
else:
    print("False")