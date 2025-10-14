import math
# Sets the bots name and the username
name = "Math_Bot"
username = input("Enter your username: ")
print(name + ": Hello, I am " + name + ", How can i help you?")

# Gives the user a way to input their equation, While true gives it an infinite loop because it is always set too true
while True:
    user_input = input(username + ": ").lower()
    # This is for addition
    if user_input in ["add", "+", "addition"]:
        try:
            print(name + ": Please enter the two numbers you would like to add." )
            number1 = float(input(username + ": "))
            number2 = float(input(username + ": "))
            total = number1 + number2
            print(f"{name}: Ok {number1} + {number2} = {total}")
            print(name + ": Okay, Whats next?")
        except ValueError:
            print(name + ": Sorry, I didn't understand that. Please try again.")
    # This is for subtraction
    elif user_input in ["subtract", "-", "subtraction"]:
        try:
            print(name + ": Please enter the two numbers you would like to subtract." )
            number1 = float(input(username + ": "))
            number2 = float(input(username + ": "))
            total = number1 - number2
            print(f"{name}: Ok {number1} - {number2} = {total}")
            print(name + ": Okay, Whats next?")
        except ValueError:
            print(name + ": Sorry, I didn't understand that. Please try again.")
    # This is for multiplication
    elif user_input in ["multiply", "*", "multiplication"]:
        try:
            print(name + ": Please enter the two numbers you would like to multiply." )
            number1 = float(input(username + ": "))
            number2 = float(input(username + ": "))
            total = number1 * number2
            print(f"{name}: Ok {number1} * {number2} = {total}")
            print(name + ": Okay, Whats next?")
        except ValueError:
            print(name + ": Sorry, I didn't understand that. Please try again.")
    # This is for division
    elif user_input in ["divide", "/", "division"]:
        try:
            print(name + ": Please enter the two numbers you would like to divide." )
            number1 = float(input(username + ": "))
            number2 = float(input(username + ": "))
            if number2 == 0:
                print(name + ": 0 is not allowed. Please try again.")
            else:
                total = number1 / number2
                print(f"{name}: Ok {number1} / {number2} = {total}")
                print(name + ": Okay, Whats next?")
        except ValueError:
            print(name + ": Sorry, I didn't understand that. Please try again.")
    # This is for the user to end interaction
    elif user_input in ["goodbye", "quit", "bye"]:
        print(name + ": Goodbye " + username + ", Have a nice day!")
    # If user inputs any others
    else:
        print("Sorry i didnt understand that,What equation would you like to solve?")