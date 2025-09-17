print("Hello world")
print("World")
print("My name is Alice")
# hello.py
print("Hello, World!")
# personal_info.py
print("Name: Alice")
print("Age: 25")
print("Location: New York")
print('This is single quotes')
print("This is double quotes")
print("""This is triple quoted string""")
import sys
print("Python version:", sys.version)
# This script prints a greeting message
print("Hi there!")
print("👋 Welcome to Python programming!")
print("1. Python was created by Guido van Rossum.")
print("2. Python is open-source.")
print("3. It supports multiple programming paradigms.")
print("4. Python is dynamically typed.")
print("5. Python is widely used in AI and Data Science.")
import os
print("Current directory:", os.getcwd())
print("Name:", "Alice", "Age:", 25, "Location:", "New York")
print("Python " + "is " + "awesome!")
num = 42
pi = 3.14
print("Value:", num, "Type:", type(num))
print("Value:", pi, "Type:", type(pi))
name = "Alice"
age = 25
print(f"My name is {name} and I am {age} years old.")
print("Apple","Banana","Cherry",sep=",")
print("Hello",end=" ")
print("World")
print("Line 1\nLine 2")         # Newline
print("Name:\tAlice")           # Tab
print("She said, \"Hello!\"")   # Double quotes inside a string
print("*")
print("**")
print("***")
for i in range(1, 4):
    print("*" * i)
print("""This is a
multi-line
string using triple quotes.""")
message = "python is fun"
print(message.upper())  # Output: PYTHON IS FUN
print("Hello", "World", sep=" - ")
# Output: Hello - World
name = "Alice"
age = 25
print("My name is {} and I am {} years old.".format(name, age))
print("{:<5} {:>1} {:>10}".format("Item", "Qty", "Price"))
print("{:<10} {:>5} {:>10.2f}".format("Apples", 3, 1.50))
print("{:<10} {:>5} {:>10.2f}".format("Bananas", 6, 2.25))
print("This is a very long line that \
continues on the next line")
print("Line one")     # Ends with newline
print("Line two")

print("This is ", end="")  # No newline
print("on the same line")
def display_info():
    print("Name: Alice")
    print("Age: 25")
    print("Location: New York")

display_info()
print("Name: Alice Johnson")
print("Email: alice@example.com")
print("Phone: +1234567890")
print("Skills: Python, HTML, CSS, JavaScript")
print("Experience: Junior Developer at XYZ Tech")
print("+----------------------------+")
print("| Alice Johnson              |")
print("| Software Developer         |")
print("| alice@example.com          |")
print("| +1234567890                |")
print("+----------------------------+")
print("Today's Date: 01/08/2025")
print("*" * 10)  # Output: **********
print('"The only way to do great work is to love what you do." - Steve Jobs')
print("--- Café Menu ---")
print("1. Tea")
print("2. Coffee")
print("3. Exit")
print("You: Hey!")
print("Friend: Hi there!")
print("You: What's up?")
print("Friend: Just learning Python. You?")
print("You: Same here 😊")
print("Day\t\tSubject")
print("Monday\t\tMath")
print("Tuesday\t\tScience")
print("Wednesday\tEnglish")
print("Thursday\tHistory")
print("Friday\t\tComputer Science")
print("Loading", end="")
print(".", end="")
print(".", end="")
print(". Done!")
print("----- User Registration Form -----")
print("Name: ____________")
print("Email: ____________")
print("Age: ____")
print("Country: ____________")
print("Signature: ____________")
print("**************")
print("* Hello, Dev! *")
print("**************")
msg = "Hello, Dev!"
border = "*" * (len(msg) + 4)
print(border)
print(f"* {msg} *")
print(border)
""" import time

for i in range(0, 101, 10):
    print(f"Progress: [{'#' * (i//10):<10}] {i}%", end="\r")
    time.sleep(0.2)
print()  # Moves to the next line after complete
 """

import platform

print("System:", platform.system())
print("Node Name:", platform.node())
print("Release:", platform.release())
print("Version:", platform.version())
print("Machine:", platform.machine())
print("Processor:", platform.processor())

for i in range(5, 0, -1):
    print(i)

print("\033[91mThis is red\033[0m")     # Red
print("\033[92mThis is green\033[0m")   # Green
print("\033[94mThis is blue\033[0m")    # Blue
print("Enter password: ********")
print("Access granted!")
import time

current_time = time.strftime("%H:%M:%S")
print("Current Time:", current_time)
filename = "data_report.txt"
print(f"You are viewing: {filename}")
print("{:<10} {:>6}".format("Name", "Score"))
print("{:<10} {:>6}".format("Alice", 95))
print("{:<10} {:>6}".format("Bob", 88))
print("{:<10} {:>6}".format("Charlie", 100))

### mini Projects

print("""\n\t*****************************
\t*    Personal Visiting Card   *
\t*****************************\n""")

# Personal Info
name = "Alice Johnson"
profession = "Software Developer"
email = "alice@example.com"
phone = "+123-456-7890"

# Card Output using alignment and escape characters
print(f"\tName      : {name}")
print(f"\tProfession: {profession}")
print(f"\tEmail     : {email}")
print(f"\tPhone     : {phone}\n")

print("\t*****************************")
print("\t*     Thank you for visiting!     *")
print("\t*****************************\n")


# Daily Motivation CLI App

import random                     # To select a random quote
from datetime import datetime     # (Bonus) To print the current date

# Step 1: Store at least 5 motivational quotes
quote1 = "Believe in yourself and all that you are."
quote2 = "Your limitation—it’s only your imagination."
quote3 = "Push yourself, because no one else is going to do it for you."
quote4 = "Great things never come from comfort zones."
quote5 = "Dream it. Wish it. Do it."

# Step 2: Put all quotes into a list for easy random selection
quotes = [quote1, quote2, quote3, quote4, quote5]

# Step 3: Choose one quote at random
selected_quote = random.choice(quotes)

# Step 4 (Bonus): Get the current date in a readable format
today = datetime.now().strftime("%A, %B %d, %Y")

# Step 5: Print the header and the selected quote with formatting
print("\n--- Daily Motivation ---")
print("Date:", today, end="\n\n")  # Bonus: shows date on a new line
print("Quote of the Day:", selected_quote, sep="\n")

# Optional: Add a footer
print("\nHave a productive day! 💪")


# Basic Portfolio Console App

# Print top border using asterisks
print("*" * 40)

# Header section with title
print("*\t\tMy Portfolio\t\t *")

# Print a separating line with dashes
print("-" * 40)

# Define personal information
name = "Alice Johnson"
age = 25
experience = "2 years in software development"
skills = ["Python", "HTML", "CSS", "JavaScript", "SQL"]

# Print name using f-string and tab for alignment
print(f"Name:\t\t{name}")  # \t aligns values in column format

# Print age
print(f"Age:\t\t{age}")

# Print experience
print(f"Experience:\t{experience}")

# Print skillset header
print("Skills:\t\t", end="")  # end="" keeps the next print on same line

# Join skills list into a comma-separated string
print(", ".join(skills))  # Print skills in a readable format

# Print bottom border
print("-" * 40)

# Closing message
print("*\tThank you for visiting!\t *")
print("*" * 40)


# CLI Menu for a Restaurant

# Print the top border and menu header
print("*" * 50)
print("\t\tWelcome to Foodie's Delight")
print("*" * 50)

# Column headers
print(f"{'Dish':<20} {'Price':<10} Description")
print("-" * 50)

# Menu items with alignment using f-strings
print(f"{'Margherita Pizza'}\t ₹250\tClassic cheese & tomato")
print(f"{'Butter Chicken':<20} ₹350\tCreamy spiced chicken curry")
print(f"{'Veg Biryani':<20} ₹300\tFragrant rice with mixed vegetables")
print(f"{'Pasta Alfredo':<20} ₹280\tRich & creamy white sauce pasta")
print(f"{'Gulab Jamun':<20} ₹100\tIndian sweet dessert\n")

# Footer
print("*" * 50)
print("\tThank you for visiting Foodie's Delight!")
print("*" * 50)


# Welcome Email Generator – Console Version

# Placeholder user information
user_name = "Alice Johnson"
user_email = "alice@example.com"

# Print a formatted welcome email
print("\n================ WELCOME EMAIL ================\n")

# Greeting line using string concatenation
print("Hello " + user_name + ",\n")

# Body using f-string and escape characters
print(f"Welcome to our platform!\n\nWe're excited to have you on board, {user_name}. "
      f"Your registered email is: {user_email}.\n")

print("Here's what you can expect:\n"
      "\t• Access to premium content\n"
      "\t• Weekly newsletters\n"
      "\t• Community support\n")

# Closing line using f-string
print(f"Feel free to reach out if you have any questions.\n\n"
      f"Best regards,\nThe Team at CodeConnect\n")

# Footer border
print("===============================================\n")


# Movie Ticket Template Generator

# Ticket details (you can replace with user input later)
movie_name = "Interstellar"
seat_number = "C12"
show_time = "7:30 PM"

# Header border
print("*" * 40)
print("*\t\t🎬 MOVIE TICKET 🎬\t     *")
print("*" * 40)

# Ticket content using f-strings and alignment
print(f"{'Movie:':<12} {movie_name}")
print(f"{'Seat No:':<12} {seat_number}")
print(f"{'Show Time:':<12} {show_time}")

# A fancy separator
print("\n" + "-" * 40)

# Thank you footer
print("*" * 40)
print("*\tEnjoy your movie! 🍿\t     *")
print("*" * 40)

# Weekly Schedule Printer

# Define a dictionary with days as keys and tasks as list of strings
weekly_tasks = {
    "Monday": ["Team meeting", "Code review", "Email replies"],
    "Tuesday": ["Project planning", "Client call"],
    "Wednesday": ["Development", "Write docs", "Test features"],
    "Thursday": ["Bug fixing", "Update roadmap"],
    "Friday": ["Demo prep", "Sprint retrospective"],
    "Saturday": ["Learning Python tutorials"],
    "Sunday": ["Rest and recharge"]
}

# Print header border
print("=" * 50)
print(" " * 15 + "My Weekly Schedule")
print("=" * 50)

# Print table header
print(f"{'Day':<10}\tTasks")

# Print separator line
print("-" * 50)

# Loop through the dictionary and print each day with tasks
for day, tasks in weekly_tasks.items():
    # Join tasks with commas and tabs for neat formatting
    task_str = ", ".join(tasks)
    print(f"{day:<10}\t{task_str}")

# Print footer border
print("=" * 50)
