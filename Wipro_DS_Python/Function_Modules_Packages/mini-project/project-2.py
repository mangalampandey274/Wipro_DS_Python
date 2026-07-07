def ispalindrome(name):
    return name == name[::-1]

def count_the_vowels(name):
    vowels = "aeiouAEIOU"
    count = 0
    for char in name:
        if char in vowels:
            count += 1
    return count

def frequency_of_letters(name):
    freq = {}
    for char in name:
        freq[char] = freq.get(char, 0) + 1
    
    result = []
    for char, count in freq.items():
        result.append(f"{char}-{count}")
    return ", ".join(result)

if __name__ == "__main__":
    name = "bob"
    
    if ispalindrome(name):
        print("Yes it is a palindrome.")
    else:
        print("No it is not a palindrome.")
    
    print(f"No of vowels: {count_the_vowels(name)}")
    print(f"Frequency of letters: {frequency_of_letters(name)}")