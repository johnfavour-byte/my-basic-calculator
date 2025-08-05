# Friendly Calculator Program

print("Hi there! Welcome to my simple calculator.")
print("You'll enter two numbers and choose what you want to do with them.")

# Ask the user for the first number
num1 = float(input("10: "))

# Ask the user for the second number
num2 = float(input("20: "))

# Ask what operation they want to perform
print("What would you like to do?")
print("Type + to Add, - to Subtract, * to Multiply, or / to Divide")
operation = input("+  (+, -, *, /): ")
 
# Do the math and show the result
if operation == '+':
    result = num1 + num2
    print(f"\nResult: {num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"\nResult: {num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"\nResult: {num1} * {num2} = {result}")
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"\nResult: {num1} / {num2} = {result}")
    else:
        print("\nError: You can't divide by zero. Try again with a different number.")
else:
    print("\nOops! That operation is not valid. Please choose +, -, *, or / only.")

print("\nThanks for using my calculator!")
