# ============================================================
# Python 101 | Grade 5: Files and Modules
# ============================================================
# Instructions:
#   Write your code beneath each exercise comment.
#   Run this file with: python exercises/grade-5/grade_5.py
#   The sample data file is at: resources/employees.csv
# ============================================================


# ------------------------------------------------------------
# Lesson 1: Reading and Writing Files
# ------------------------------------------------------------

# Exercise 5.1
# Create a file called products.txt and write five product names to it,
# one per line.

# YOUR CODE HERE


# Exercise 5.2
# Read products.txt back and print each line without the trailing newline.

# YOUR CODE HERE


# Exercise 5.3
# Append two more product names to products.txt.
# Read the file again and confirm all seven names appear.

# YOUR CODE HERE


# Exercise 5.4
# Read products.txt into a list and print only the lines
# that contain the letter "a" (case-insensitive).

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 2: CSV Files
# ------------------------------------------------------------

# Exercise 5.5
# Write a CSV file called my_products.csv with columns:
# name, category, price. Include at least five rows.

# YOUR CODE HERE


# Exercise 5.6
# Read my_products.csv using DictReader.
# Print only the products with a price above 20.

# YOUR CODE HERE


# Exercise 5.7
# Read my_products.csv, add a discounted_price column (price * 0.9),
# and write the updated data to discounted_products.csv.

# YOUR CODE HERE


# Exercise 5.8
# Read resources/employees.csv and collect all unique departments
# into a set. Print them.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 3: Importing Modules
# ------------------------------------------------------------

# Exercise 5.9
# Use the datetime module to print today's date in the format DD-MM-YYYY.

# YOUR CODE HERE


# Exercise 5.10
# Use os.listdir() to list all files in the exercises/grade-5/ directory.

# YOUR CODE HERE


# Exercise 5.11
# Use random.choice() to pick a random department from:
# ["Engineering", "Finance", "HR", "Marketing", "Data"]

# YOUR CODE HERE


# Exercise 5.12 (Challenge)
# Read resources/employees.csv using the csv module.
# Write its contents to employees.json using the json module.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 4: Creating Your Own Modules
# ------------------------------------------------------------

# Exercise 5.13
# In this same directory, create a file called helpers.py with two functions:
#   - format_salary(salary): returns a string like "£80,000"
#   - is_high_earner(salary, threshold=60000): returns True/False
#
# Then import and use both functions below.

# YOUR CODE HERE
