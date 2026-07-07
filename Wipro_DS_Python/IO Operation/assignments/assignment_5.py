with open('sample.txt', 'r') as file:
    words = file.read().split()
    longest_word = max(words, key=len)
    print(f"Longest word: {longest_word}")