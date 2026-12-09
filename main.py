# adds two number
def add(a, b):
    return a + b


# subtracts two number
def subtract(a, b):
    return a - b


# multiply two number
def multiplication(a, b):
    return a * b


# divides two number
def divide(a, b):
    if b == 0:
        return "cannot divide by zero"

    return a / b


# enter number for operation
first_number = float(input("Enter the first number:    "))
second_number = float(input("Enter the second number:    "))

# select operation for number
operation = input(
    "enter + for add, enter - for subtraction, enter * for multiplication and "
    "enter / for division:    ")


# operation as user input
match operation:
    case "+":
        result = add(first_number, second_number)
    case "-":
        result = subtract(first_number, second_number)
    case "*":
        result = multiplication(first_number, second_number)
    case "/":
        result = divide(first_number, second_number)


# display only it is a main file
if __name__ == "__main__":
    print("your result is: ", result)
