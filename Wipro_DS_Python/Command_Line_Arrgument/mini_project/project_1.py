import sys

def calculate_happiness():
    # Reading arguments from the command line
    # sys.argv[0] is the script name, so we start from index 1
    string1 = sys.argv[1].split('-')
    string2 = sys.argv[2].split('-')
    given_numbers = sys.argv[3].split('-')

    happiness = 0

    # Calculating happiness based on the rules
    for num in given_numbers:
        if num in string1:
            happiness += 1
        elif num in string2:
            happiness -= 1
            
    print(happiness)

if __name__ == "__main__":
    calculate_happiness()