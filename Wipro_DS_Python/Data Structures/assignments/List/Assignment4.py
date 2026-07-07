numbers = []
print("Enter 5 integers:")
for i in range(5):
    num = int(input())
    numbers.append(num)
print("List:", numbers)

element = int(input("Enter the element to count: "))
count = numbers.count(element)
print("Number of occurrences of", element, "is", count)