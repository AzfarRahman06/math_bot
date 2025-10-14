import math
# Sets the bots name and the username
name = "Math_Bot"
username = input("Enter your username: ")
print(name + ": Hello, I am " + name + ", How can i help you? If you need help press H for a list. :)")

#List of functions the Math_bot can do and used as a help text
help_text = f"""""
{name}: Hello, I am {name}, I can help with your equations. here is a list of stuff I can do for you:
>Addition       --> Add, +, Addition
>Subtraction    --> Subtract, -, Subtraction
>Multiplication --> Multiply, *, Multiplication
>Division       --> Divide, /, Division
>Percentage     --> %, Percent, Percentage
>Power          --> Power, ^, Raise, to the power
>Sqrt           --> sqrt, Square root
>Help list      --> H, Help, Menu
>Exit           --> Exit, Quit, Goodbye, Bye
"""""
# Function to safely get a number from user input
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Math_Bot: Sorry, that’s not a valid number. Please try again.")

# Gives the user a way to input their equation, While true gives it an infinite loop because it is always set too true
while True:
    user_input = input(username + ": ").lower()

    # This is for addition
    if user_input in ["add", "+", "addition"]:
            print(name + ": Please enter the two numbers you would like to add." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 + number2
            print(f"{name}: Ok {number1} + {number2} = {total}")
            print(name + ": Okay, Whats next?")

    # This is for subtraction
    elif user_input in ["subtract", "-", "subtraction"]:
            print(name + ": Please enter the two numbers you would like to subtract." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 - number2
            print(f"{name}: Ok {number1} - {number2} = {total}")
            print(name + ": Okay, Whats next?")

    # This is for multiplication
    elif user_input in ["multiply", "*", "multiplication"]:
            print(name + ": Please enter the two numbers you would like to multiply." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 * number2
            print(f"{name}: Ok {number1} * {number2} = {total}")
            print(name + ": Okay, Whats next?")

    # This is for division
    elif user_input in ["divide", "/", "division"]:
            print(name + ": Please enter the two numbers you would like to divide." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            if number2 == 0:
                print(name + ": 0 is not allowed. Please try again.")
            else:
                total = number1 / number2
                print(f"{name}: Ok {number1} / {number2} = {total}")
                print(name + ": Okay, Whats next?")

    # If customer wants a percentage
    elif user_input in ["%", "percentage", "percent"]:
            print(name + ": Please enter the two numbers you would like to %" )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = (number2/100)*number1
            print(f"{name}: Ok {number1} % {number2} = {total}")

    # This is if the user wants to figure out the power of a number
    elif user_input in ["power", "^", "raise", "to the power"]:

            print(name + ": Please enter the two numbers you would like to raise." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = math.pow(number1, number2)
            print(f"{name}: Ok {number1} ^ {number2} = {total}")

    # If the user wants the square root of a number
    elif user_input in ["sqrt", "square root"]:

            print(name + ": Please enter the number you would like to square root." )
            number1 = get_number(username + ": ")
            if number1 < 0:
                print(name + ": 0 is not allowed. Please try again.")
            else:
                total = math.sqrt(number1)
                print(f"{name}: ok, The square root of {number1} = {total}")

    elif user_input in ["h", "help", "menu"]:
        print(help_text)

    # This is for the user to end interaction
    elif user_input in ["goodbye", "quit", "bye", "exit"]:
        print(name + ": Goodbye " + username + ", Have a nice day!")
        break
    # If user inputs any others
    else:
        print("Sorry i didnt understand that, What equation would you like to solve?")