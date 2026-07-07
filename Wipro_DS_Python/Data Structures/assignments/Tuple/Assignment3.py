n = int(input("Enter the number of elements: "))

lst = []

for i in range(n):
    element = input("Enter element: ")
    lst.append(element)

print("List:", lst)

# Convert list to tuple
t = tuple(lst)

print("Tuple:", t)