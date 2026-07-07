elements = input("Enter set elements separated by spaces: ").split()

s = set(elements)

print("Original Set:", s)

item = input("Enter the item to remove: ")

if item in s:
    s.remove(item)
    print("Updated Set:", s)
else:
    print("Item not found in the set.")