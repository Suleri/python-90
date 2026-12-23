def addition(a, b):
    return a + b

def subtraction(a, b):

    return a - b

def input_numbers():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    return num1, num2

def main():
    num1, num2 = input_numbers()
    print("Addition: ", addition(num1, num2))
    print("Subtraction: ", subtraction(num1, num2))

main()