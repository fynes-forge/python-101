# ============================================================
# Python 101 | Grade 6: Error Handling and Debugging
# ============================================================
# Instructions:
#   Write your code beneath each exercise comment.
#   Run this file with: python exercises/grade-6/grade_6.py
# ============================================================


# ------------------------------------------------------------
# Lesson 1: Errors and Exceptions
# ------------------------------------------------------------

# Exercise 6.1
# Write code that deliberately causes a TypeError.
# Read the traceback and note the line number.
# Then comment it out.

# YOUR CODE HERE


# Exercise 6.2
# Cause a KeyError by accessing a key that doesn't exist in a dictionary.
# Comment it out after reading the error.

# YOUR CODE HERE


# Exercise 6.3
# Cause an IndexError by accessing an index that is out of range on a list.
# Comment it out after reading the error.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 2: Try and Except
# ------------------------------------------------------------

# Exercise 6.4
# Write a function safe_divide(a, b) that returns a / b.
# If b is zero, print a clear message and return None.

# YOUR CODE HERE


# Exercise 6.5
# Write a function read_file(path) that returns the file contents.
# If the file does not exist, return a clear error message string.

# YOUR CODE HERE


# Exercise 6.6
# Write a loop that keeps asking the user for a valid positive integer.
# Reject anything that is not a number or is less than 1.
# Print "Valid input: X" when they succeed.

# YOUR CODE HERE


# Exercise 6.7
# Write a try/except/else/finally block.
# In try: convert a string to int.
# In except: print "Conversion failed".
# In else: print "Conversion succeeded: X".
# In finally: print "Done."
# Run it once with "42" and once with "hello".

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 3: Raising Exceptions
# ------------------------------------------------------------

# Exercise 6.8
# Write a function set_age(age) that raises a ValueError
# if age is below 0 or above 150.
# Test it with a valid age and an invalid age inside a try/except.

# YOUR CODE HERE


# Exercise 6.9
# Create a custom exception class InsufficientStockError.
# Write a function reduce_stock(current, amount) that raises it
# when current - amount would go below 0.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 4: Debugging
# ------------------------------------------------------------

# Exercise 6.10
# The function below has a bug. Use print debugging to find and fix it.

def calculate_average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)

# This should print 4.0 — does it?
result = calculate_average([2, 4, 6])
print(result)


# Exercise 6.11
# The function below has a bug — it always returns None.
# Fix it.

def format_salary(salary):
    formatted = f"£{salary:,}"

# YOUR FIX HERE


# Exercise 6.12 (Challenge)
# Write a function that receives a list of mixed types and raises a TypeError
# with a helpful message when it encounters a non-numeric value.
# Use it to process [10, 20, "thirty", 40] and catch the exception.

# YOUR CODE HERE
