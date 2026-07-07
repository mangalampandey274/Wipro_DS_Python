user_input = input("Enter text to append: ")
with open('sample.txt', 'a') as file:
    file.write("\n" + user_input)