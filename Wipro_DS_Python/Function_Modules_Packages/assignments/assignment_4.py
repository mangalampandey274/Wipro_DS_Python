def count_case(s):
    upper = sum(1 for char in s if char.isupper())
    lower = sum(1 for char in s if char.islower())
    print(f"Upper case: {upper}, Lower case: {lower}")

if __name__ == "__main__":
    count_case("Hello World")