numbers = [10, -5, 20, 0, -12, 7, 3, -1, 15, -9]

try:
    index = int(input("Enter index (0-9): "))
    value = numbers[index]
    if value >= 0:
        print(f"The number {value} is positive.")
    else:
        print(f"The number {value} is negative.")
except IndexError:
    print("Error: Invalid index. Please enter a number between 0 and 9.")
except ValueError:
    print("Error: Please enter a valid integer index.")