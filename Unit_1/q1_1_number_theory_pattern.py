# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math


def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n: int):
    factors = []
    temp = abs(n)
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = [int(d) for d in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return s == s[::-1]


def compute_gcd_lcm(a: int, b: int):
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = abs(a * b) // gcd_val if gcd_val != 0 else 0
    return gcd_val, lcm_val


def print_pyramid(rows: int):
    for i in range(1, rows + 1):
        print(" " * (rows - i) * 2, end="")
        for j in range(1, i + 1):
            print(f"{j} ", end="")
        for j in range(i - 1, 0, -1):
            print(f"{j} ", end="")
        print()


def main():
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime Check & Prime Factors")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Option (Placeholder)")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice! Please try again.")
            continue

        if choice == "0":
            print("Exiting program. Goodbye!")
            break
        elif choice == "5":
            pass
            print("This option is reserved for a future feature.")
        elif choice == "1":
            try:
                num = int(input("Enter an integer: "))
            except ValueError:
                print("Invalid integer input.")
                continue
            print(f"Is {num} prime? -> {'Yes' if is_prime(num) else 'No'}")
            print(f"Prime factors of {num}: {prime_factors(num)}")
        elif choice == "2":
            try:
                num = int(input("Enter an integer: "))
            except ValueError:
                print("Invalid integer input.")
                continue
            print(f"Armstrong: {'Yes' if is_armstrong(num) else 'No'}")
            print(f"Palindrome: {'Yes' if is_palindrome(num) else 'No'}")
        elif choice == "3":
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
            except ValueError:
                print("Invalid integer input.")
                continue
            gcd_val, lcm_val = compute_gcd_lcm(a, b)
            print(f"GCD({a}, {b}) = {gcd_val}")
            print(f"LCM({a}, {b}) = {lcm_val}")
        elif choice == "4":
            try:
                rows = int(input("Enter number of rows (1-15): "))
                if rows < 1:
                    raise ValueError
            except ValueError:
                print("Please enter a positive integer.")
                continue
            print_pyramid(rows)


if __name__ == "__main__":
    main()
