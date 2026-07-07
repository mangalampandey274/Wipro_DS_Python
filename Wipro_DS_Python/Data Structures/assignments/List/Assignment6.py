numbers = []
print("Enter 5 integers:")
for i in range(5):
    num = int(input())
    numbers.append(num)

print("Original List:", numbers)

new_item = int(input("Enter the new item to insert: "))

numbers.insert(1, new_item)
print("Updated List:", numbers)