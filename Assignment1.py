# ============================================================
#   CLASS 1 — HOMEWORK QUESTIONS
#   Python Foundations
#   Total Questions: 10


# ─────────────────────────────────────────────
# QUESTION 1 — Variables & print()
# ─────────────────────────────────────────────
# Create three variables:
#   - your_name  → your full name (string)
#   - your_age   → your age (integer)
#   - your_city  → the city you live in (string)
#
# Then print the following sentence using those variables:
#   "My name is Ali, I am 20 years old and I live in Karachi."
#
# (Replace Ali, 20, and Karachi with your own variable values.)

# Write your code below:
name = "Wajeeha"
age = 22
city = ("Karachi")
print("My name is",name, ", I am",age,"years old and I live in",city)

# ─────────────────────────────────────────────
# QUESTION 2 — Arithmetic Operations
# ─────────────────────────────────────────────
# A shopkeeper sells 3 items:
#   - Rice bag    → Rs. 350
#   - Cooking oil → Rs. 480
#   - Sugar bag   → Rs. 120
#
# Write a program that:
#   1. Stores each price in a variable.
#   2. Calculates the total cost.
#   3. Calculates a 10% discount on the total.
#   4. Calculates the final price after the discount.
#   5. Prints the total, discount amount, and final price.
rice_bag = 350
cooking_oil = 480
sugar_bag = 120
print("Rice Bag",rice_bag, "Cooking ol",cooking_oil,"Sugar Bag",sugar_bag)
total_cost = rice_bag + cooking_oil + sugar_bag
print("Total Cost",total_cost)
discount = total_cost * 0.1
print("Discount", discount)
final_price = total_cost - discount
print("Total Cost",total_cost, "Discount", discount, "Final Price",final_price)

# ─────────────────────────────────────────────
# QUESTION 3 — Type Conversion & Input
# ─────────────────────────────────────────────
# Write a program that:
#   1. Asks the user to enter their birth year.
#   2. Calculates their approximate age (use current year = 2024).
#   3. Prints: "You are approximately X years old."
birth_year = int(input("Enter your birth year!!"))
approx_age = 2024 - birth_year
print("you are Approximately", approx_age,"years old")

# ─────────────────────────────────────────────
# QUESTION 4 — if / elif / else
# ─────────────────────────────────────────────
# Write a program that asks the user to enter the current temperature
# (in Celsius) and then prints a clothing suggestion:
#
#   temperature > 35  → "It's very hot! Wear light clothes."
#   temperature 25-35 → "It's warm. A t-shirt is fine."
#   temperature 15-24 → "It's a bit cool. Consider a jacket."
#   temperature < 15  → "It's cold! Wear a warm coat."
temp = int(input("Enter the current temperature"))
if temp > 35:
    print("It's very hot! Wear light clothes.")
elif  25 <= temp <= 35:
    print("It's warm. A t-shirt is fine.")    
elif 15 <= temp <= 24:
    print("It's a bit cool. Consider a jacket.")
else:
    print("It's cold! Wear a warm coat.")

# ─────────────────────────────────────────────
# QUESTION 5 — if / elif / else (Grade Calculator)
# ─────────────────────────────────────────────
# Write a program that:
#   1. Asks the user to enter marks out of 100.
#   2. Prints the grade based on these rules:
#        90 – 100  → Grade A  (Excellent)
#        75 –  89  → Grade B  (Good)
#        60 –  74  → Grade C  (Average)
#        50 –  59  → Grade D  (Below Average)
#         0 –  49  → Grade F  (Fail)
#   3. Also print "Congratulations!" if the student passed (marks >= 50).
#      Print "Better luck next time." if the student failed.        
marks = int(input("Enter your marks:"))
if 90 <= marks <= 100:
    print("Grade A")
elif marks>=75:
    print("Grade B")   
elif marks>=60:
    print("Grade C") 
elif marks >= 50:
    print("Grade D")    
elif 0 <= marks <= 49:
    print("Fail")
else:
    print("Invalid number..")     

if  50 <= marks<=100:
    print("Congratulations!")
elif 0 <= marks <= 49:
    print("beter luck next time")  

# ─────────────────────────────────────────────
# QUESTION 6 — for Loop
# ─────────────────────────────────────────────
# Write a program that prints the multiplication table
# for any number entered by the user.
#
# Example output (if user enters 7):
#   7 x 1  =  7
#   7 x 2  = 14
#   7 x 3  = 21
#   ...
#   7 x 10 = 70    
table = int(input("Enter the number for multiplication"))
for i in range(1, 10):
     print(table , 'x' , i , "=",table * i)

# ─────────────────────────────────────────────
# QUESTION 7 — for Loop + List
# ─────────────────────────────────────────────
# You are given this list of exam scores:
#   scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
#
# Write a program that loops through the list and:
#   1. Prints each score.
#   2. Prints "Pass" next to the score if it is >= 50.
#      Prints "Fail" next to the score if it is < 50.
#
# Example output:
#   72 → Pass
#   88 → Pass
#   45 → Fail
#   ...

# Write your code below:
scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
for x in scores:
    if x >= 50:
        print("Score:",x,"-> Pass")
    else:
        print("Score:",x,"-> Fail") 

# ─────────────────────────────────────────────
# QUESTION 8 — while Loop
# ─────────────────────────────────────────────
# Write a number guessing game:
#   1. Set a secret number (you choose it, e.g. 7).
#   2. Ask the user to guess the number.
#   3. Keep asking until they guess correctly.
#   4. Each wrong guess should print one of these hints:
#        "Too high! Try again." — if their guess is too big
#        "Too low! Try again."  — if their guess is too small
#   5. When they get it right, print:
#        "Correct! You got it in X tries."
#      (where X is how many attempts they made)

# Write your code below:
sec_num = 9
tries = 0

user_num = int(input("Guess the number"))
while sec_num != user_num:  
    if user_num > sec_num:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")

    user_num = int(input("Guess the number"))
    tries += 1    
print("you got it in", tries, "tries")     


# ─────────────────────────────────────────────
# QUESTION 9 — Functions
# ─────────────────────────────────────────────
# Write the following two functions and then call both of them:
#
# Function 1: is_even(number)
#   - Takes one number as input.
#   - Returns True if the number is even, False if it is odd.
#
# Function 2: celsius_to_fahrenheit(celsius)
#   - Takes a temperature in Celsius.
#   - Returns the temperature in Fahrenheit.
#   - Formula: F = (C × 9/5) + 32
#
# After defining both functions:
#   - Ask the user to enter a number and print whether it is even or odd.
#   - Ask the user to enter a Celsius temperature and print the Fahrenheit value.

# Write your code below:
# Write the following two functions and then call both of them:
#
# Function 1: is_even(number)
#   - Takes one number as input.
#   - Returns True if the number is even, False if it is odd.
#
# Function 2: celsius_to_fahrenheit(celsius)
#   - Takes a temperature in Celsius.
#   - Returns the temperature in Fahrenheit.
#   - Formula: F = (C × 9/5) + 32
#
# After defining both functions:
#   - Ask the user to enter a number and print whether it is even or odd.
#   - Ask the user to enter a Celsius temperature and print the Fahrenheit value.


def even_num(number):
    return number % 2 == 0

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

num = int(input("Enter a number: "))

if even_num(num):
    print("The number is even.")
else:
    print("The number is odd.")

celsius = float(input("Enter temperature in Celsius: "))

fahrenheit = celsius_to_fahrenheit(celsius)

print("Temperature in Fahrenheit:", fahrenheit)

# ─────────────────────────────────────────────
# QUESTION 10 — Lists + Functions (Putting it all together)
# ─────────────────────────────────────────────
# Write a function called analyse_scores(scores) that:
#   - Takes a list of numbers (scores) as input.
#   - Calculates and RETURNS a dictionary with:
#       "highest"  → the highest score
#       "lowest"   → the lowest score
#       "average"  → the average score (rounded to 2 decimal places)
#       "passed"   → count of scores that are >= 50
#       "failed"   → count of scores that are < 50
#
# Then call the function with this list:
#   scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
#
# Print each result clearly. Example output:
#   Highest Score : 95
#   Lowest Score  : 40
#   Average Score : 70.7
#   Passed        : 8
#   Failed        : 2

def analyse_scores(scores):
    result = {
        "highest": max(scores),
        "lowest": min(scores),
        "average": round(sum(scores) / len(scores), 2),
        "passed": len([score for score in scores if score >= 50]),
        "failed": len([score for score in scores if score < 50])
    }
    return result

scores = [72, 88, 45, 95, 60, 53, 78, 91, 40, 85]
analysis = analyse_scores(scores)
print("Highest Score :", analysis["highest"])
print("Lowest Score  :", analysis["lowest"])
print("Average Score :", analysis["average"])
print("Passed        :", analysis["passed"])
print("Failed        :", analysis["failed"])