numbers = []
print("Enter 5 integers:")
for i in range(5):
    num = int(input())
    numbers.append(num)
print("Original List:", numbers)
numbers.reverse()
print("Reversed List:", numbers)