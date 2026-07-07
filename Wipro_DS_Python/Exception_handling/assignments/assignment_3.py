try:
    filename = input("Enter file name: ")
    with open(filename, 'r') as file:
        print(file.read().title())
except FileNotFoundError:
    print("Error: The specified file does not exist.")