import math
import re
import random
import time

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
>Equation       --> Equation, Calculate
>Quiz           --> Quiz, Start Quiz
>History        --> History, Past, Previous
>Clear history  --> Clear History, Clear
>Help list      --> H, Help, Menu
>Exit           --> Exit, Quit, Goodbye, Bye
"""""

# Generates random numbers for the quiz
def gen_number(difficulty):
    if difficulty == "easy":
        return random.randint(0, 10)
    elif difficulty == "hard":
        return random.randint(-50, 50)
    else:
        return random.randint(-100, 100)

# To create random math questions for the user
def generate_question(difficulty="medium", ops=None):
    if ops is None:
        ops = ["+", "-", "*", "/"]

    if isinstance(ops, (list, tuple)):
        ops = random.choice(ops)
    else:
        ops = str(ops)

    a, b = gen_number(difficulty), gen_number(difficulty)

    if ops == "+":
        question = f"{a} + {b}"
        answer = a + b
    elif ops == "-":
        question = f"{a} - {b}"
        answer = a - b
    elif ops == "*":
        question = f"{a} * {b}"
        answer = a * b
    elif ops == "/":
        while b == 0:
            b = gen_number(difficulty)
        question = f"{a} / {b}"
        answer = a / b
    else:
            print(f"{name}: Operator is not implemented.")

    return question, answer

# Checks if the users input is correct with the tollerence
def _is_correct(user_val, correct_val, tol=0.005):
    # tolerant match for floats (e.g., division)
    try:
        return abs(float(user_val) - float(correct_val)) <= tol
    except Exception:
        return False

# This is to start the quiz
def start_quiz(name, username, get_number_func, history_list,
               num_questions=5, difficulty="medium", ops=None, timed=True):
    print(f"{name}: Starting a {difficulty} quiz with {num_questions} question(s).")
    if timed:
        print(f"{name}: I’ll time you—answer as fast (and as accurately) as you can!")

    score = 0
    best_streak = 0
    streak = 0
    total_time = 0.0

    for i in range(1, num_questions + 1):
        q, ans = generate_question(difficulty, ops)
        print(f"{name}: Q{i}: {q} = ?")
        t0 = time.time()
        user_ans = get_number_func(f"{username}: ")
        t1 = time.time()

        elapsed = t1 - t0
        total_time += elapsed

        if _is_correct(user_ans, ans):
            score += 1
            streak += 1
            best_streak = max(best_streak, streak)
            print(f"{name}: ✅ Correct! ({elapsed:.2f}s)")
        else:
            streak = 0
            print(f"{name}: ❌ Incorrect. Correct answer was {ans:g} ({elapsed:.2f}s)")

        # (optional) log each question into history
        history_list.append(f"Q{i}: {q} = {ans:g} | Your answer: {user_ans}")

    avg_time = total_time / num_questions if num_questions else 0.0
    print(f"\n{name}: Quiz complete!")
    print(f"{name}: Score: {score}/{num_questions} | Best streak: {best_streak} | Avg time: {avg_time:.2f}s")

    # (optional) final quiz summary into history
    history_list.append(f"[QUIZ] {difficulty} | {score}/{num_questions} correct | best streak {best_streak} | avg {avg_time:.2f}s")


# Function to safely get a number from user input
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Math_Bot: Sorry, that’s not a valid number. Please try again.")
# Function to let the user create an equation
def get_equation(prompt):
    while True:
      equation = input(prompt)

    # This checks the equation making sure it only allows numbers, math symbols and spaces
      if not re.match(r'^[0-9+\-*/().\s%^]+$', equation):
          print("Invalid equation. Please use only numbers and math symbols (+, -, *, /, ^, %, (, )).")
          continue
        # This makes it so the user can use ^ for power
      equation = equation.replace("^", "**")

      try:
        # Safely evaluate the equation
            result = eval(equation)
            return equation, result
      except Exception:
            print("Invalid equation. Please try again.")

# Creates a list of history calculations user has done
history = []

# Gives the user a way to input their equation, While true gives it an infinite loop because it is always set too true
while True:
    user_input = input(username + ": ").lower()

    # This is for addition
    if user_input in ["add", "+", "addition"]:
            print(name + ": Please enter the two numbers you would like to add." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 + number2
            history.append(f"{number1} + {number2} = {total}")
            print(f"{name}: Ok {number1} + {number2} = {total}")
            print(name + ": Okay, Whats next?")

    # This is for subtraction
    elif user_input in ["subtract", "-", "subtraction"]:
            print(name + ": Please enter the two numbers you would like to subtract." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 - number2
            history.append(f"{number1} - {number2} = {total}")
            print(f"{name}: Ok {number1} - {number2} = {total}")
            print(name + ": Okay, Whats next?")

    # This is for multiplication
    elif user_input in ["multiply", "*", "multiplication"]:
            print(name + ": Please enter the two numbers you would like to multiply." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = number1 * number2
            history.append(f"{number1} * {number2} = {total}")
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
                history.append(f"{number1} / {number2} = {total}")
                print(f"{name}: Ok {number1} / {number2} = {total}")
                print(name + ": Okay, Whats next?")

    # If customer wants a percentage
    elif user_input in ["%", "percentage", "percent"]:
            print(name + ": Please enter the two numbers you would like to %" )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = (number2/100)*number1
            history.append(f"{number1} % {number2} = {total}")
            print(f"{name}: Ok {number1} % {number2} = {total}")

    # This is if the user wants to figure out the power of a number
    elif user_input in ["power", "^", "raise", "to the power"]:
            print(name + ": Please enter the two numbers you would like to raise." )
            number1 = get_number(username + ": ")
            number2 = get_number(username + ": ")
            total = math.pow(number1, number2)
            history.append(f"{number1} ** {number2} = {total}")
            print(f"{name}: Ok {number1} ^ {number2} = {total}")

    # If the user wants the square root of a number
    elif user_input in ["sqrt", "square root"]:
            print(name + ": Please enter the number you would like to square root." )
            number1 = get_number(username + ": ")
            if number1 < 0:
                print(name + ": Negatives is not allowed. Please try again.")
            else:
                total = math.sqrt(number1)
                history.append(f"{number1} ** {number2} = {total}")
                print(f"{name}: ok, The square root of {number1} = {total}")

    # If a user wants to input an equation
    elif user_input in ["equation", "calculate"]:
       equation, total = get_equation(username + ": ")
       history.append(f"{equation} = {total}")
       print(f"{name}: ok the result is {total}")
       print(name + ": Okay, Whats next?")

    # Checks the history of all calculations that has been done
    elif user_input in ["history", "past", "previous"]:
        if history:
            print(f"{name}: Here's what we've done so far:")
            for entry in history:
                print(" •", entry)
        else:
            print(f"{name}: No history yet. Try a calculation first!")

    # Clears history
    elif user_input in ["clear history", "clear"]:
        if history:
         history.clear()
         print(f"{name}: history has been cleared.")
        else:
            print(f"{name}: No history yet. Try a calculation first!")

    # If the user wants to start the quiz
    elif user_input in ["start quiz", "quiz"]:
        print(f"{name}: what difficulty would you like? Easy, Medium or Hard?")
        difficulty = input(f"{username}: ").strip().lower()

        if difficulty in ["easy"]:
            difficulty = "easy"

        elif difficulty in ["medium"]:
            difficulty = "medium"

        elif difficulty in ["hard"]:
            difficulty = "hard"
        else:
            print(f"{name}: Not a valid difficulty. I'l set it to medium.")
            difficulty = "medium"

        print(f"{name}: Ok {difficulty}.")
        print(f"{name}: How many questions would you like?")
        try:
            num = int(input(f"{username}: "))
            if num <= 0:
                print(f"{name}: Not a valid number. Try again.")
        except ValueError:
            print(f"{name}: Not a valid number. I will set it to 5.")
            num = 5

        # Start the quiz (uses your existing get_number + history)
        start_quiz(name, username, get_number, history, num_questions=num, difficulty=difficulty, ops=None, timed=True)
        print(f"{name}: Try again, See if you can improve.")

    # A help menu to show the user what the math_bot can do
    elif user_input in ["h", "help", "menu"]:
        print(help_text)

    # This is for the user to end interaction
    elif user_input in ["goodbye", "quit", "bye", "exit"]:
        print(name + ": Goodbye " + username + ", Have a nice day!")
        break
    # If user inputs any others
    else:
        print("Sorry i didnt understand that, Press H if you need any help.:)")