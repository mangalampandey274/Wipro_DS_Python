set1 = set(input("Enter elements of Set 1 separated by spaces: ").split())

set2 = set(input("Enter elements of Set 2 separated by spaces: ").split())

result = set1.union(set2)

print("Union of the sets:", result)