"""Examples of functions, parameters, return values, lambda and list comprehension."""
def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

square = lambda number: number * number
marks = [35, 72, 88, 41, 29, 95]
passing_marks = [mark for mark in marks if mark >= 40]

if __name__ == "__main__":
    print("Average:", calculate_average(marks))
    print("Square of 6:", square(6))
    print("Passing marks:", passing_marks)
