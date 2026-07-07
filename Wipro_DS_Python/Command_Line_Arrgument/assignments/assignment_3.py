import sys

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Usage: python assignment_3.py 1 2 3 4 5 6 7 8 9 11
if __name__ == "__main__":
    numbers = [int(arg) for arg in sys.argv[1:]]
    prime_sum = sum(num for num in numbers if is_prime(num))
    print(prime_sum)