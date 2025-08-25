# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()


# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

def check_letter():
    letter = input("Enter a letter (a-z or A-Z) and determine its type: ").lower()
    if letter in ('a', 'e', 'i', 'o', 'u'):
        print(f"The letter {letter} is a vowel.")
    else: 
        print(f"The letter {letter} is a consonant.")

# Call the function
check_letter()

# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    age = int(input("Please enter your age: "))
    voting_age = 18
    if age > 0:
        if age > voting_age:
            print("You're eligible to vote")
        else:
            print("You're not eligible to vote")
    


# Call the function
check_voting_eligibility()

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    dog_age = int(input("Input a dog's age: "))
    if dog_age > 0:
        if dog_age <= 2:
            print(f"The dog's age in dog years is {dog_age + 10}.")
        elif dog_age > 2:
            print(f"The dog's age in dog years is {dog_age + 7}.")
            
# Call the function
calculate_dog_years()


# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    cold = input("Is it cold? (y/n): ").lower()
    raining = input("Is it raining? (y/n): ").lower()
    b = ['y','yes']
    if cold in ['y','n','no','yes'] and raining in ['y','n','no','yes']:

        message_id = None
        if cold in b and raining in b: message_id = 0 
        elif cold in b and not raining in b: message_id = 1
        elif not cold in b and raining in b: message_id = 2
        else: message_id = 3


        message = ["Wear a waterproof coat.", 
               "Wear a warm coat.", 
               "Carry an umbrella.",
               "Wear light clothing."
               ][message_id]
        print(message)
    else: 
        print("Please enter valid input y/n for each questions")

# Call the function
weather_advice()


# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.

def determine_season():
    month_map = {
        "jan": 1, "january": 1,
        "feb": 2, "february": 2,
        "mar": 3, "march": 3,
        "apr": 4, "april": 4,
        "may": 5,
        "jun": 6, "june": 6,
        "jul": 7, "july": 7,
        "aug": 8, "august": 8,
        "sep": 9, "sept": 9, "september": 9,
        "oct": 10, "october": 10,
        "nov": 11, "november": 11,
        "dec": 12, "december": 12,
    }

    month_str = input("Enter the month of the year (Jan - Dec): ").strip().lower()
    if month_str not in month_map:
        print("Invalid month. Please enter a valid month name (Jan, February).")
        return

    try:
        day = int(input("Enter the day of the month: ").strip())
    except:
        print("Invalid day. Please enter a numeric day.")
        return

    m = month_map[month_str]
    d = day

    days_in_month = {1:31, 2:29, 3:31, 4:30, 5:31, 6:30, 7:31, 8:31, 9:30, 10:31, 11:30, 12:31}
    if d < 1 or d > days_in_month[m]:
        print("Invalid day for the given month.")
        return

    def on_or_after(a, b):
        return a[0] > b[0] or (a[0] == b[0] and a[1] >= b[1])

    def on_or_before(a, b):
        return a[0] < b[0] or (a[0] == b[0] and a[1] <= b[1])

    md = (m, d)

    if on_or_after(md, (12, 21)) or on_or_before(md, (3, 19)):
        season = "Winter"
    elif on_or_after(md, (3, 20)) and on_or_before(md, (6, 20)):
        season = "Spring"
    elif on_or_after(md, (6, 21)) and on_or_before(md, (9, 21)):
        season = "Summer"
    else:
        season = "Fall"

    print(season)


determine_season()


# Exercise 6: Number Guessing Game
#
# Write a Python function named `guess_number` that allows a user to guess a predetermined number within a range.
#
# Requirements:
# - Set a fixed number as the target for guessing (e.g., 42).
# - Prompt the user to guess a number within a range (e.g., 1 to 100).
# - Allow the user to guess up to five times.
# - After each guess, use conditional statements with AND, OR, and NOT to give the user hints like:
#   - "Guess is too low" or "Guess is too high."
#   - "Last chance!" when they are on their fifth guess.
# - Print "Congratulations, you guessed correctly!" if they guess the number.
# - Print "Sorry, you failed to guess the number in five attempts." if they do not succeed.
#
# Hints:
# - Use a for loop with a range to limit guesses to five.
# - Use logical AND, OR, and NOT to check conditions and provide appropriate feedback.

def guess_number():
    number = 25
    trial = 5
    while (trial > 0):
        user_guess = input("guess a number within a range (1 to 100): ")
        
        if user_guess.isnumeric() and trial >= 0 and trial <= 100:
            user_guess = int(user_guess)
            if (trial != 2):
                if user_guess > number:
                    print("Guess is too high.")
                elif user_guess < number:
                    print("Guess is too low")
                else:
                    print("Congratulations, you guessed correctly!")
                    break
            else:
                print("Last chance!")
            trial -= 1
            if trial == 0:
                print("Sorry, you failed to guess the number in five attempts.")
        else:
            print("Write valid number")

    
# Call the function
guess_number()


