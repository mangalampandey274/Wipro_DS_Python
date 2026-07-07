n = int(input("Enter the number of tuples: "))

tuple_list = []
for i in range(n):
    print("Enter 3 elements for tuple", i + 1)
    a = int(input())
    b = int(input())
    c = int(input())

    t = (a, b, c)
    tuple_list.append(t)

print("Original List:", tuple_list)

new_list = []

for t in tuple_list:
    new_tuple = t[:-1] + (100,)
    new_list.append(new_tuple)

print("Updated List:", new_list)