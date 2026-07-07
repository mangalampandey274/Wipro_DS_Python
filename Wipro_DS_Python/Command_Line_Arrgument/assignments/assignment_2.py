import sys

# Usage: python assignment_2.py "Hello everyone"
if __name__ == "__main__":
    message = sys.argv[1]
    print(f"File name: {sys.argv[0]}")
    print(f"Welcome message: {message}")