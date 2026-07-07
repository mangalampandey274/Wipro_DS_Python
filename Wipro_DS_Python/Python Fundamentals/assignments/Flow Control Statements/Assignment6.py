#Assignment 6: Write a program to check if a given number is prime or not

num = int(input("Enter a number: "))

if num <= 1:
    print(num, "is not a Prime number.")
else:
    isPrime = True

    for i in range(2, num):
        if num % i == 0:
            isPrime = False
            break

    if isPrime:
        print(num, "is a Prime number.")
    else:
        print(num, "is not a Prime number.")