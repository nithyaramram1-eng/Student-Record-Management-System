"""Examples of functions, parameters, return values, lambda,
list comprehension and exception handling."""

def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0


square = lambda number: number * number

marks = [35, 72, 88, 41, 29, 95]
passing_marks = [mark for mark in marks if mark >= 40]


# Exception handling example
def exception_example():
    try:
        number = 10 / 0
        print(number)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    finally:
        print("Program execution completed")


if __name__ == "__main__":
    print("Average:", calculate_average(marks))
    print("Square of 6:", square(6))
    print("Passing marks:", passing_marks)

    exception_example()
