dict1 = {}
dict2 = {}
dict3 = {}

n1 = int(input("Enter number of elements in Dictionary 1: "))
for i in range(n1):
    key = int(input("Enter key: "))
    value = int(input("Enter value: "))
    dict1[key] = value

n2 = int(input("Enter number of elements in Dictionary 2: "))
for i in range(n2):
    key = int(input("Enter key: "))
    value = int(input("Enter value: "))
    dict2[key] = value

n3 = int(input("Enter number of elements in Dictionary 3: "))
for i in range(n3):
    key = int(input("Enter key: "))
    value = int(input("Enter value: "))
    dict3[key] = value

result = {}
result.update(dict1)
result.update(dict2)
result.update(dict3)

print("Concatenated Dictionary:", result)