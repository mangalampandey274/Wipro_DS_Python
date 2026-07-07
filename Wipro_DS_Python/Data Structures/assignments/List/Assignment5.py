list1 = []
list2 = []
print("Enter 5 elements for List 1:")
for i in range(5):
    num = int(input())
    list1.append(num)

print("Enter 5 elements for List 2:")
for i in range(5):
    num = int(input())
    list2.append(num)

list2 = list1 + list2

print("List 1:", list1)
print("List 2 after appending List 1 at the front:", list2)