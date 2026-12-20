# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math
from datetime import datetime


class NegativeSqrtError(Exception):
    """Custom exception raised when taking the square root of a negative number."""
    pass


def log_calculation(history: list, operation: str, expression: str, result):
    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "operation": operation,
        "expression": expression,
        "result": result,
    })


def show_history(history: list):
    if not history:
        print("No valid calculations recorded yet.")
        return
    print("\n--- Calculation History ---")
    for idx, entry in enumerate(history, start=1):
        print(f"{idx}. [{entry['timestamp']}] {entry['operation']}: {entry['expression']} = {entry['result']}")


def main():
    history = []

    while True:
        print("\n=== Fault-Tolerant Scientific Calculator ===")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (a^b)")
        print("6. Square Root (sqrt)")
        print("7. Logarithm (log base 10)")
        print("8. Trigonometry (sin / cos / tan in degrees)")
        print("9. View Calculation History")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Exiting calculator. Goodbye!")
            break
        if choice == "9":
            show_history(history)
            continue

        status = "FAILED"
        try:
            if choice in {"1", "2", "3", "4", "5"}:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                if choice == "1":
                    result = a + b
                    op, expr = "Addition", f"{a} + {b}"
                elif choice == "2":
                    result = a - b
                    op, expr = "Subtraction", f"{a} - {b}"
                elif choice == "3":
                    result = a * b
                    op, expr = "Multiplication", f"{a} * {b}"
                elif choice == "4":
                    result = a / b
                    op, expr = "Division", f"{a} / {b}"
                else:
                    result = math.pow(a, b)
                    op, expr = "Power", f"{a} ^ {b}"
            elif choice == "6":
                x = float(input("Enter a non-negative number: "))
                if x < 0:
                    raise NegativeSqrtError("Cannot calculate square root of a negative number.")
                result = math.sqrt(x)
                op, expr = "Square Root", f"sqrt({x})"
            elif choice == "7":
                x = float(input("Enter a positive number: "))
                if x <= 0:
                    raise ValueError("Logarithm is only defined for positive numbers.")
                result = math.log10(x)
                op, expr = "Log10", f"log10({x})"
            elif choice == "8":
                func = input("Enter trig function (sin/cos/tan): ").strip().lower()
                deg = float(input("Enter angle in degrees: "))
                rad = math.radians(deg)
                if func == "sin":
                    result = math.sin(rad)
                elif func == "cos":
                    result = math.cos(rad)
                elif func == "tan":
                    result = math.tan(rad)
                else:
                    raise ValueError("Invalid trigonometric function. Use sin, cos, or tan.")
                op, expr = f"Trig ({func})", f"{func}({deg}°)"
            else:
                raise ValueError("Invalid menu choice.")
        except NegativeSqrtError as e:
            print(f"Custom Error: {e}")
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except OverflowError:
            print("Error: Numeric result overflowed.")
        except ValueError as e:
            print(f"Value Error: {e}")
        else:
            status = "SUCCESS"
            rounded = round(result, 6)
            print(f"Result: {rounded}")
            log_calculation(history, op, expr, rounded)
        finally:
            print(f"[Audit Status] Operation {status}.")


if __name__ == "__main__":
    main()
