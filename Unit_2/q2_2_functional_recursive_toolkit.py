# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

TOTAL_OPERATIONS = 0


def increment_ops(step: int = 1):
    global TOTAL_OPERATIONS
    local_note = f"Incrementing by {step}"
    TOTAL_OPERATIONS += step
    return local_note


def fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(lst):
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])


def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)


def apply_discount(value: float, discount_pct: float = 10.0) -> float:
    return round(value * (1 - discount_pct / 100), 2)


def run_data_pipeline(numbers, discount_pct=10.0):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: apply_discount(x, discount_pct=discount_pct), cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared


def main():
    while True:
        print("\n=== Functional Data Pipeline & Recursive Toolkit ===")
        print("1. Recursive Fibonacci Sequence")
        print("2. Recursive Factorial")
        print("3. Recursive List Sum & Binary Search")
        print("4. Data Pipeline (filter, map, lambda)")
        print("5. Show Total Operations Executed (Global Scope)")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "0":
            print(f"Exiting. Total operations executed: {TOTAL_OPERATIONS}")
            break
        elif choice == "1":
            n = int(input("How many terms? "))
            seq = [fibonacci(i) for i in range(n)]
            increment_ops()
            print("Fibonacci sequence:", seq)
        elif choice == "2":
            n = int(input("Enter non-negative integer: "))
            if n < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                increment_ops()
                print(f"{n}! = {factorial(n)}")
        elif choice == "3":
            raw = input("Enter integers separated by spaces: ")
            nums = sorted(int(x) for x in raw.split())
            target = int(input("Enter target value to search: "))
            increment_ops(2)
            print("Sorted list:", nums)
            print("Recursive sum:", recursive_sum(nums))
            idx = binary_search(nums, target)
            print(f"Binary search index of {target}: {idx}")
        elif choice == "4":
            raw = input("Enter numbers separated by spaces: ")
            nums = [float(x) for x in raw.split()]
            disc = input("Enter discount % (default 10): ").strip()
            discount_pct = float(disc) if disc else 10.0
            cleaned, evens, discounted, squared = run_data_pipeline(nums, discount_pct=discount_pct)
            increment_ops()
            print("Cleaned (>=0):", cleaned)
            print("Even numbers:", evens)
            print(f"Discounted ({discount_pct}%):", discounted)
            print("Squared evens:", squared)
        elif choice == "5":
            print(f"Total operations executed so far: {TOTAL_OPERATIONS}")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
