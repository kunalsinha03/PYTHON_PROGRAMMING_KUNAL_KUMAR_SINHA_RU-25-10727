# Name: Kunal Kumar Sinha
# Roll Number: RU-25-10727
# Unit: 2
# Question: 2.2

count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)


def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


def binary_search(lst, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid-1)
    else:
        return binary_search(lst, key, mid+1, high)


def add(a, b=10):
    return a + b


def operation(a, b):
    global count
    count += 1
    return a * b


def display(name, age):
    print("Name:", name)
    print("Age:", age)


while True:
    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Lambda, Map and Filter")
    print("0. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(lst))

    elif choice == 4:
        lst = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        key = int(input("Enter search element: "))
        print("Position:", binary_search(lst, key, 0, len(lst)-1))

    elif choice == 5:
        print("Default Argument Result:", add(5))
        display(age=20, name="Mohammad Taherul Raza")
        print("Operation Result:", operation(5, 4))
        print("Total Operations:", count)

    elif choice == 6:
        lst = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, lst))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        result = list(map(lambda x: x ** 2, evens))

        print("Original List:", lst)
        print("Cleaned List:", clean)
        print("Even Numbers:", evens)
        print("Squared Values:", result)

    elif choice == 0:
        print("Program Exited.")
        break

    else:
        print("Invalid Choice!")