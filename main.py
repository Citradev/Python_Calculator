while True:
    num1 = float(input('Enter num1: '))
    num2 = float(input('Enter num2: '))

    operation = input('''Select operation: 
    add (+) 
    subtract (-) 
    multiply (*) 
    divide (/)
    --> ''').lower()

    if operation == '+' or operation == 'add':
        print('The answer is:', num1 + num2)
    elif operation == '-' or operation == 'subtract':
        print('The answer is:', num1 - num2)
    elif operation == '*' or operation == 'multiply':
        print('The answer is:', num1 * num2)
    elif operation == '/' or operation == 'divide':
        if num2 != 0:
            print('The answer is:', num1 / num2)
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid operation selected.")

    again = input("Wanna calculate again? (yes/no): ").lower()
    if again != 'yes':
        print("Bye! 👋")
        break
