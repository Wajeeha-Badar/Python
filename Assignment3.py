
# ============================================================
#   CLASS 3 — HOMEWORK QUESTIONS
#   Functions, Loops & OOP
#   Total Questions: 10
# ============================================================
#   Instructions:
#     - Write your answer below each question.
#     - Do NOT delete the question comments.
#     - Run your code after each question to test it.
#     - Questions 1-3  → Functions
#     - Questions 4-6  → Loops
#     - Questions 7-10 → OOP
# ============================================================


# ─────────────────────────────────────────────
# QUESTION 1 — Functions (Basic)
# ─────────────────────────────────────────────
# A mobile phone shop gives discounts based on the price:
#
#   Price >= 100,000  → 15% discount
#   Price >= 50,000   → 10% discount
#   Price >= 20,000   →  5% discount
#   Price <  20,000   →  No discount
#
# Write a function called phone_discount(price) that:
#   1. Figures out the correct discount percentage.
#   2. Calculates the discount amount.
#   3. Calculates the final price after discount.
#   4. RETURNS the final price.
#
# Then call it 3 times with different prices and print results.
#
# Example:
#   phone_discount(120000) → Final price: Rs.102000.0 (15% off)
#   phone_discount(60000)  → Final price: Rs.54000.0  (10% off)
#   phone_discount(15000)  → Final price: Rs.15000.0  (no discount)

# Write your code below:
def phone_discount(price):
    if price >= 100000:
        dis_percent = 15
    elif price >= 50000:
        dis_percent = 10
    elif price >= 20000:
        dis_percent = 5
    else:
        dis_percent = 0
    discount_amount = price * dis_percent / 100
    final_price = price - discount_amount
    return final_price

result1 = phone_discount(120000)
print("Phone price is Rs:120000 -> The final price is Rs.",result1)

result2 = phone_discount(60000)
print("Phone price is Rs:60000 -> The final price is Rs.",result2)

result3 = phone_discount(15000)
print("Phone price is Rs:15000 -> The final price is Rs.",result3)

# ─────────────────────────────────────────────
# QUESTION 2 — Functions (Default Parameters + Return)
# ─────────────────────────────────────────────
# Write a function called pizza_order(size, toppings=1, extra_cheese=False)
# that calculates the total price of a pizza order.
#
# Pricing rules:
#   Size:
#     "small"  → Rs. 400
#     "medium" → Rs. 650
#     "large"  → Rs. 900
#   Each topping costs Rs. 80  (toppings default = 1)
#   Extra cheese adds Rs. 120  (extra_cheese default = False)
#
# The function should:
#   - Calculate and RETURN the total price.
#   - Print a short summary inside the function showing what was ordered.
#
# Call the function at least 3 times with different combinations.
#
# Example:
#   pizza_order("large", toppings=3, extra_cheese=True)
#   → Large pizza | 3 toppings | Extra cheese: Yes | Total: Rs.1260

# Write your code below:
def pizza_order(size, toppings=1, extra_cheese=False):

    if size == "small":
        basic_price = 400
    elif size == "medium":
        basic_price = 650
    elif size == "large":
        basic_price = 900
    else:
        ("Invalid choice.. Please choose small, medium por large.")
        return None
    topping_cost = toppings * 80
    cheese_cost = 120 if extra_cheese else 0

    total = basic_price + topping_cost + cheese_cost 
    print(f"{size.capitalize()} pizza | {toppings} topping(s) | "
          f"Extra cheese: {'Yes' if extra_cheese else 'No'} | Total: Rs.{total}")

    return total

pizza_order("large", toppings=3, extra_cheese=True)
pizza_order("medium", toppings=2)
pizza_order("small")
pizza_order("medium", toppings=4, extra_cheese=True)

# ─────────────────────────────────────────────
# QUESTION 3 — Functions (Multiple Return Values + Scope)
# ─────────────────────────────────────────────
# Write a function called analyse_text(sentence) that:
#   1. Counts the total number of words.
#   2. Counts the total number of characters (excluding spaces).
#   3. Finds the longest word.
#   4. Returns ALL THREE values at once.
#
# Then ask the user to enter a sentence and call the function.
# Print the results clearly.
#
# Example:
#   Input   : "Python is an amazing programming language"
#   Output  :
#     Words       : 6
#     Characters  : 36
#     Longest word: programming

# Write your code below:
def analyse_text(sentence):
    word = sentence.split()

    total_words = len(word)
    total_characters = len(sentence.replace(" ",""))
    longest_word = max(word , key=len)
    return total_words , total_characters , longest_word
sentence = input("Enter a sentence: ")

word_count, char_count, longest = analyse_text(sentence)

print(f"Words       : {word_count}")
print(f"Characters  : {char_count}")
print(f"Longest word: {longest}")


# ─────────────────────────────────────────────
# QUESTION 4 — Loops (for + range + accumulator)
# ─────────────────────────────────────────────
# A factory produces items every day of the week.
# Daily production numbers (Monday to Sunday):
#
#   production = [120, 95, 140, 110, 130, 80, 60]
#
# Write a program using a for loop that:
#   1. Prints each day's production with the day name.
#      (index 0 = Monday, index 1 = Tuesday, ... index 6 = Sunday)
#   2. Tracks and prints the RUNNING TOTAL after each day.
#   3. After the loop, prints:
#        - Total weekly production
#        - Highest single-day production
#        - Lowest single-day production
#        - Average daily production (rounded to 1 decimal)
#        - Number of days that met the target (target = 100 units)
#
# Example output (first 2 lines):
#   Monday    : 120 units | Running Total: 120
#   Tuesday   :  95 units | Running Total: 215

# Write your code below:
production = [120, 95, 140, 110, 130, 80, 60]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

target = 100
running_total = 0
highest = production[0]
lowest = production[0]
days_met_target = 0

for i in range(len(production)):
    day_name = days[i]
    daily_production = production[i]
    running_total += daily_production
    print(f"{day_name:<10}: {daily_production:>3} units| Running total{running_total}")

    if daily_production > highest:
        highest = daily_production

    if daily_production < lowest:
        lowest = daily_production

    if daily_production >= target:
        days_met_target += 1

average = round(running_total / len(production), 1)

print("-" * 45)
print(f"Total weekly production   : {running_total}")
print(f"Highest single-day output : {highest}")
print(f"Lowest single-day output  : {lowest}")
print(f"Average daily production  : {average}")
print(f"Days meeting target (>={target}): {days_met_target}")
# ─────────────────────────────────────────────
# QUESTION 5 — Loops (while + break + continue)
# ─────────────────────────────────────────────
# Build a simple QUIZ GAME using a while loop.
#
# Rules:
#   - Store at least 4 questions in a list. Each question is a
#     tuple: (question_text, correct_answer)
#   - Ask each question one by one.
#   - If the answer is correct → print "Correct! ✔" and add 1 point.
#   - If the answer is wrong   → print "Wrong! The answer was X."
#   - If the user types "skip" → use continue to skip that question.
#   - If the user types "quit" → use break to end the game early.
#   - At the end, print the final score out of total questions asked.
#
# Sample questions you can use (or make your own):
#   ("What is the capital of Pakistan?", "islamabad")
#   ("How many days are in a week?", "7")
#   ("What language are we learning?", "python")
#   ("What is 15 + 27?", "42")

# Write your code below:
questions = [
    ("What is the capital of Pakistan?","islamabad"),
    ("How many days are in a week?", "7"),
    ("What language are we learning?", "python"),
    ("What is 10 + 20?", "30")
]
index = 0
score = 0
ask_ques = 0
print("=== Quiz Qame ===")
print("Type 'skip' to skip a question, or 'quit' to end the game early")

while index < len(questions):
    question,answer = questions[index]

    user_ans = input (f"Q{index + 1}: {question}\n").strip().lower()
    if user_ans == "quit":
        print("You quit the game early")
        break
    if user_ans == "skip":
        print("Question Skipped")
        index += 1
        continue
    ask_ques += 1
    if user_ans == answer.lower():
        print("Correct Answer ✔")
        score += 1
    else:
        print("Wrong !!! The correct Answer is ",answer)    
    index += 1

print("=== Game Over  ===")
print(f"Final Score: {score}/ {ask_ques}")

# ─────────────────────────────────────────────
# QUESTION 6 — Loops (Nested loops — real-world)
# ─────────────────────────────────────────────
# A school has 3 classes: A, B, C.
# Each class has 4 students with the following marks:
#
#   class_data = {
#       "Class A": [85, 72, 91, 68],
#       "Class B": [55, 78, 63, 90],
#       "Class C": [40, 88, 74, 59],
#   }
#
# Write a program using NESTED LOOPS that:
#   1. Loops through each class.
#   2. Inside, loops through each student's marks.
#   3. Prints each student's mark and whether they Passed (>=50) or Failed.
#   4. After each class, prints the class average.
#   5. After all classes, prints which class had the HIGHEST average.
#
# Example (for Class A):
#   Class A:
#     Student 1: 85 → Pass
#     Student 2: 72 → Pass
#     Student 3: 91 → Pass
#     Student 4: 68 → Pass
#   Class A Average: 79.0

# Write your code below:
class_data = {
    "Class A": [85, 72, 91, 68],
    "Class B": [55, 78, 63, 90],
    "Class C": [40, 88, 74, 59],
}

highest_avg = 0
best_class = ""

for class_name, class_marks in class_data.items():
    print(f"\n{class_name}:")

    total = 0

    for i in range(len(class_marks)):
        marks = class_marks[i]

        if marks >= 50:
            result = "Pass"
        else:
            result = "Fail"

        print(f"Student {i + 1}: {marks} -> {result}")

        total += marks

    average = total / len(class_marks)
    print(f"{class_name} Average: {average}")

    if average > highest_avg:
        highest_avg = average
        best_class = class_name

print(f"\nClass with the highest average: {best_class} ({highest_avg})")


# ─────────────────────────────────────────────
# QUESTION 7 — OOP (Class + __init__ + Methods)
# ─────────────────────────────────────────────
# Create a class called MobilePhone with:
#
#   Attributes (set in __init__):
#     brand       → e.g. "Samsung"
#     model       → e.g. "Galaxy S24"
#     battery     → starts at 100 (always, regardless of input)
#     is_on       → starts as False (phone is off by default)
#
#   Methods:
#     power_on()        → if already on, print "Already on."
#                         otherwise set is_on = True and print a message.
#     power_off()       → if already off, print "Already off."
#                         otherwise set is_on = False and print a message.
#     make_call(mins)   → if phone is off, print "Turn on the phone first."
#                         otherwise reduce battery by (mins * 2).
#                         If battery drops below 0, set it to 0 and
#                         print "Battery died during the call!"
#                         Otherwise print call duration and remaining battery.
#     charge(percent)   → increase battery by percent, max 100.
#                         Print the new battery level.
#     status()          → print brand, model, battery %, and on/off state.
#
# Create TWO phones and test all methods on each.

# Write your code below:
class mobilePhone:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
        self.battery = 100
        self.is_on = False
    def powerOn(self):
        if self.is_on:
            print("Already On")
        else:
            self.is_on = True
            print("The phone is on Now")
    def powerOff(self):
        if not self.is_on:
            print("Already OFF")
        else:
            self.is_on = False
            print("The phone is OFF now")
    def makeCall(self,mins):
        if not self.is_on:  
            print("Turn On the phone first")
        else:
            self.battery -= mins*2 
            if self.battery < 0:
                self.battery = 0
                print("Battery died during the call!") 
            else:
                print(f"Call duration: {mins} minutes")
                print(f"Remaining battery: {self.battery}%")    
    def charge(self,percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        print(f"Battery charged to {self.battery}%")
    def status(self):
        state = "On" if self.is_on else "Off"
        print("Phone Status")
        print("Brand",self.brand)
        print("Model",self.model)
        print("Battery",self.battery,"%")
        print("State",state)
phone1 = mobilePhone("Samsung", "Galaxy S24")


phone1.status()
phone1.powerOn()
phone1.makeCall(20)
phone1.charge(15)
phone1.status()
phone1.powerOff()

phone2 = mobilePhone("Apple", "iPhone 16")
phone2.makeCall(10)
phone2.powerOn()
phone2.makeCall(60)
phone2.charge(30)
phone2.status()
phone2.powerOff()

# ─────────────────────────────────────────────
# QUESTION 8 — OOP (Class with a list + methods)
# ─────────────────────────────────────────────
# Create a class called ShoppingCart that models an
# online shopping cart.
#
#   Attributes (set in __init__):
#     customer_name  → name of the customer
#     items          → empty list (will store dictionaries)
#
#   Each item in the list is a dictionary:
#     { "name": "Milk", "price": 120, "qty": 2 }
#
#   Methods:
#     add_item(name, price, qty=1)
#       → Add the item to the list. If the item already exists,
#         increase its quantity instead.
#
#     remove_item(name)
#       → Remove the item by name. If not found, print a message.
#
#     get_total()
#       → Return the total cost (price × qty for all items).
#
#     view_cart()
#       → Print a formatted receipt showing all items,
#         their quantities, prices, and the grand total.
#
# Create a cart, add 4 items, remove 1, then print the receipt.

# Write your code below:
class ShoppingCart:

    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.items = []

    def add_item(self, name, price, qty=1):

        for item in self.items:
            if item["name"] == name:
                item["qty"] += qty
                print(f"{qty} more {name} added.")
                return

        self.items.append({
            "name": name,
            "price": price,
            "qty": qty
        })

        print(f"{name} added to cart.")

    def remove_item(self, name):
        for item in self.items:
            if item["name"] == name:
                self.items.remove(item)
                print(f"{name} removed from cart.")
                return

        print("Item not found.")

    def get_total(self):
        total = 0

        for item in self.items:
            total += item["price"] * item["qty"]

        return total

    def view_cart(self):
        print("\n===== RECEIPT =====")
        print("Customer:", self.customer_name)

        for item in self.items:
            subtotal = item["price"] * item["qty"]

            print(
                f"{item['name']} | "
                f"Qty: {item['qty']} | "
                f"Price: {item['price']} | "
                f"Total: {subtotal}"
            )

        print("-------------------")
        print("Grand Total:", self.get_total())
        
cart = ShoppingCart("Wajeeha")

cart.add_item("Milk", 120, 2)
cart.add_item("Bread", 80, 1)
cart.add_item("Eggs", 25, 12)
cart.add_item("Juice", 180, 1)

cart.remove_item("Bread")

cart.view_cart()


# ─────────────────────────────────────────────
# QUESTION 9 — OOP (Inheritance)
# ─────────────────────────────────────────────
# Create a base class called Employee with:
#   Attributes: name, employee_id, base_salary
#   Methods:
#     get_info()     → print name, ID, and base salary
#     get_salary()   → return base_salary
#
# Then create TWO child classes that inherit from Employee:
#
#   class FullTimeEmployee(Employee):
#     Extra attribute: department
#     Overrides get_salary() → adds a monthly bonus of Rs. 5,000
#     Overrides get_info()   → also shows department + final salary
#
#   class PartTimeEmployee(Employee):
#     Extra attribute: hours_per_week
#     Overrides get_salary() → salary = base_salary × (hours_per_week / 40)
#     Overrides get_info()   → also shows hours per week + final salary
#
# Create at least 2 full-time and 2 part-time employees.
# Store all 4 in a single list.
# Loop through the list and call get_info() on each.
# At the end, print who earns the most.

# Write your code below:
class Employee:
    def __init__(self, name, employee_id, base_salary):
        self.name = name
        self.employee_id = employee_id
        self.base_salary = base_salary

    def get_salary(self):
        return self.base_salary

    def get_info(self):
        print(f"Name: {self.name}, ID: {self.employee_id}, Base Salary: Rs. {self.base_salary}")


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, base_salary, department):
        super().__init__(name, employee_id, base_salary)
        self.department = department

    def get_salary(self):
        return self.base_salary + 5000

    def get_info(self):
        print(f"Name: {self.name}, ID: {self.employee_id}, Department: {self.department}, "
              f"Final Salary: Rs. {self.get_salary()}")


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, base_salary, hours_per_week):
        super().__init__(name, employee_id, base_salary)
        self.hours_per_week = hours_per_week

    def get_salary(self):
        return self.base_salary * (self.hours_per_week / 40)

    def get_info(self):
        print(f"Name: {self.name}, ID: {self.employee_id}, Hours/Week: {self.hours_per_week}, "
              f"Final Salary: Rs. {self.get_salary():.2f}")


# Create employees
emp1 = FullTimeEmployee("Ali Khan", "FT001", 50000, "Engineering")
emp2 = FullTimeEmployee("Sara Ahmed", "FT002", 60000, "Marketing")
emp3 = PartTimeEmployee("Bilal Hussain", "PT001", 40000, 20)
emp4 = PartTimeEmployee("Ayesha Malik", "PT002", 45000, 30)

# Store in a single list
employees = [emp1, emp2, emp3, emp4]

# Loop through and display info
print("----- Employee Details -----")
for emp in employees:
    emp.get_info()

# Find who earns the most
top_earner = max(employees, key=lambda e: e.get_salary())

print("\n----- Highest Earner -----")
print(f"{top_earner.name} earns the most with a salary of Rs. {top_earner.get_salary():.2f}")



# ─────────────────────────────────────────────
# QUESTION 10 — OOP (Full Mini Project)
# ─────────────────────────────────────────────
# Build a HOSPITAL APPOINTMENT SYSTEM using OOP.
#
# Create a class called Doctor with:
#   Attributes: name, specialization, fee
#   Method: get_info() → print doctor details
#
# Create a class called Appointment with:
#   Attributes:
#     patient_name
#     doctor         → a Doctor OBJECT (not just a name)
#     date
#     is_confirmed   → starts as False
#   Methods:
#     confirm()      → set is_confirmed = True, print confirmation
#     cancel()       → set is_confirmed = False, print cancellation
#     summary()      → print full details of the appointment
#
# Create a class called Hospital with:
#   Attributes:
#     hospital_name
#     appointments   → empty list
#   Methods:
#     book_appointment(patient_name, doctor, date)
#       → create an Appointment object and add to the list
#     view_all()     → print summary of every appointment
#     count_confirmed() → return how many appointments are confirmed
#
# Demo:
#   1. Create 2 or 3 Doctor objects.
#   2. Create a Hospital object.
#   3. Book 3 or 4 appointments using different doctors.
#   4. Confirm some, cancel some.
#   5. Call view_all() and count_confirmed().

# Write your code below:
class Doctor:
    def __init__(self, name, specialization, fee):
        self.name = name
        self.specialization = specialization
        self.fee = fee

    def get_info(self):
        print(f"Dr. {self.name} | Specialization: {self.specialization} | Fee: Rs. {self.fee}")


class Appointment:
    def __init__(self, patient_name, doctor, date):
        self.patient_name = patient_name
        self.doctor = doctor          # this is a Doctor OBJECT
        self.date = date
        self.is_confirmed = False

    def confirm(self):
        self.is_confirmed = True
        print(f"✅ Appointment for {self.patient_name} with Dr. {self.doctor.name} on {self.date} is CONFIRMED.")

    def cancel(self):
        self.is_confirmed = False
        print(f"❌ Appointment for {self.patient_name} with Dr. {self.doctor.name} on {self.date} is CANCELLED.")

    def summary(self):
        status = "Confirmed" if self.is_confirmed else "Not Confirmed"
        print(f"Patient: {self.patient_name} | Doctor: {self.doctor.name} "
              f"({self.doctor.specialization}) | Date: {self.date} | "
              f"Fee: Rs. {self.doctor.fee} | Status: {status}")


class Hospital:
    def __init__(self, hospital_name):
        self.hospital_name = hospital_name
        self.appointments = []

    def book_appointment(self, patient_name, doctor, date):
        new_appointment = Appointment(patient_name, doctor, date)
        self.appointments.append(new_appointment)
        print(f"📅 Appointment booked for {patient_name} with Dr. {doctor.name} on {date}.")
        return new_appointment

    def view_all(self):
        print(f"\n----- All Appointments at {self.hospital_name} -----")
        for appt in self.appointments:
            appt.summary()

    def count_confirmed(self):
        count = 0
        for appt in self.appointments:
            if appt.is_confirmed:
                count += 1
        return count


# ───────────── Demo ─────────────

# 1. Create Doctor objects
doc1 = Doctor("Ahsan Raza", "Cardiologist", 3000)
doc2 = Doctor("Fatima Noor", "Dermatologist", 2000)
doc3 = Doctor("Usman Tariq", "Orthopedic", 2500)

# 2. Create a Hospital object
hospital = Hospital("City Care Hospital")

# 3. Book appointments
appt1 = hospital.book_appointment("Hassan Ali", doc1, "2025-07-10")
appt2 = hospital.book_appointment("Zara Sheikh", doc2, "2025-07-11")
appt3 = hospital.book_appointment("Imran Baig", doc3, "2025-07-12")
appt4 = hospital.book_appointment("Mahnoor Iqbal", doc1, "2025-07-13")

# 4. Confirm some, cancel some
appt1.confirm()
appt2.confirm()
appt3.cancel()
appt4.confirm()

# 5. View all + count confirmed
hospital.view_all()

print(f"\nTotal Confirmed Appointments: {hospital.count_confirmed()}")

# ============================================================
#   END OF CLASS 3 HOMEWORK
#   Submit your completed file to your instructor.
# ============================================================