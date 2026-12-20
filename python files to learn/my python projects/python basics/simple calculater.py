print("""This is a simple calculater it can only do sum(+) munice(-) multiply(*) division(/)
enter the operation you want to perform in the operation section .
Enter exit if you want to exit the operation section .

""")
while True:
    try:
        number1 = int(input("Enter a number: \t"))
        operation = input("Enter a operation: \t")
        number2 = int(input("Enter another number: \t"))

        if operation == "+":
            print(number1 + number2)

        elif operation == "/":
            print(number1 / number2)
        elif operation == "*":
            print(number1 * number2)
        elif operation == "-":
            print(number1 - number2)
        elif number1 == "exit" or number2 == "exit" or operation == "exit":
            break
        else:
            print("Invalid operation")
            print("try again")
    except ValueError:
        print("Invalid number")




