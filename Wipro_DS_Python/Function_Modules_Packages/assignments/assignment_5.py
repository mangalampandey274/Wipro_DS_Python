def print_even(numbers):
    print([num for num in numbers if num % 2 == 0])

if __name__ == "__main__":
    print_even([1, 2, 3, 4, 5, 6, 7, 8, 9])