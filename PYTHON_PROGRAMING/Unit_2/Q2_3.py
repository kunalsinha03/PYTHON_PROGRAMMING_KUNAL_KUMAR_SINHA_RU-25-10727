# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 2
# Question: 2.3

import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():
    while True:
        print("\n===== SCIENTIFIC CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("0. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 0:
                print("Calculator Closed.")
                break

            if choice not in range(1, 11):
                raise ValueError("Invalid choice")

            if choice in [1, 2, 3, 4, 5]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = a + b
                elif choice == 2:
                    result = a - b
                elif choice == 3:
                    result = a * b
                elif choice == 4:
                    result = a / b
                else:
                    result = math.pow(a, b)

            else:
                a = float(input("Enter number: "))

                if choice == 6:
                    if a < 0:
                        raise NegativeSqrtError("Negative square root not allowed")
                    result = math.sqrt(a)

                elif choice == 7:
                    result = math.log(a)

                elif choice == 8:
                    result = math.sin(math.radians(a))

                elif choice == 9:
                    result = math.cos(math.radians(a))

                else:
                    result = math.tan(math.radians(a))

            print("Result:", result)
            history.append(result)

        except ValueError as e:
            print("Value Error:", e)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

        except OverflowError:
            print("Error: Number is too large.")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        except Exception as e:
            print("Error:", e)

        else:
            print("Calculation Successful.")

        finally:
            print("Audit Status: Operation Completed.")

    print("\nCalculation History:", history)


calculator()