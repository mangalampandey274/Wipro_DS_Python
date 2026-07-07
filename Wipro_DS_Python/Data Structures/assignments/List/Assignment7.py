numbers = []
print("Enter 5 integers:")
for i in range(5):
    num = int(input())
    numbers.append(num)

print("Original List:", numbers)

index = int(input("Enter the index to remove: "))

if index >= 0 and index < len(numbers):
    numbers.pop(index)
    print("Updated List:", numbers)
else:
    print("Invalid index!")