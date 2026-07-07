word_to_find = input("Enter word to count: ")
with open('sample.txt', 'r') as file:
    words = file.read().split()
    count = words.count(word_to_find)
    print(f"Frequency: {count}")