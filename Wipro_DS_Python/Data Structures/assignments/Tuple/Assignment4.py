n = int(input("Enter the number of elements: "))

lst = []

for i in range(n):
    element = input("Enter element: ")
    lst.append(element)

t = tuple(lst)

search = input("Enter the element to find index: ")

if search in t:
    print("Index of", search, "is", t.index(search))
else:
    print("Element not found.")