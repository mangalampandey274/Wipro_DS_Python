numbers = []
print("Enter 5 integers:")
for i in range(5):
    num = int(input())
    numbers.append(num)

print("Original List:", numbers)

element = int(input("Enter the element to remove: "))

if element in numbers:
    numbers.remove(element)
    print("Updated List:", numbers)
else:
    print("Element not found in the list.")