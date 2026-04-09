# ============================================================
# Python 101 | Grade 7: Object-Oriented Programming
# ============================================================
# Instructions:
#   Write your code beneath each exercise comment.
#   Run this file with: python exercises/grade-7/grade_7.py
# ============================================================


# ------------------------------------------------------------
# Lesson 1 & 2: Classes, Objects, Attributes, and Methods
# ------------------------------------------------------------

# Exercise 7.1
# Define a Product class with attributes: name, category, price.
# Create three Product instances with different values.
# Print all attributes for each.

# YOUR CODE HERE


# Exercise 7.2
# Add a describe() method to Product that prints a formatted summary,
# e.g. "Coffee (Drinks) — £3.50"

# YOUR CODE HERE


# Exercise 7.3
# Add a class attribute currency = "GBP" and use it in describe().

# YOUR CODE HERE


# Exercise 7.4
# Add an apply_discount(percent) method that reduces the price.
# Apply a 10% discount to one product and print the new price.

# YOUR CODE HERE


# Exercise 7.5
# Add a @staticmethod called is_valid_price(price) that returns
# True if price is a positive number, False otherwise.
# Test it with a valid and invalid value.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 3: Inheritance
# ------------------------------------------------------------

# Exercise 7.6
# Create a DigitalProduct subclass of Product.
# Add a download_url attribute.
# Override describe() to include the URL.

# YOUR CODE HERE


# Exercise 7.7
# Create a PhysicalProduct subclass of Product.
# Add a weight_kg attribute.
# Override describe() to include the weight.

# YOUR CODE HERE


# Exercise 7.8
# Use isinstance() to confirm that a DigitalProduct is also an instance
# of Product. Print the result.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lesson 4: Dunder Methods
# ------------------------------------------------------------

# Exercise 7.9
# Add __str__ and __repr__ to your Product class.
# Print a product object and call repr() on it.

# YOUR CODE HERE


# Exercise 7.10
# Add __eq__ to compare two products by price.
# Test with two products at the same price and two at different prices.

# YOUR CODE HERE


# Exercise 7.11
# Add __lt__ to Product and use sorted() on a list of product objects.
# Print the sorted list using their __str__ representation.

# YOUR CODE HERE


# Exercise 7.12 (Challenge)
# Create a Catalogue class that holds a list of Products.
# Implement __len__ (returns number of products)
# and __contains__ (checks if a product name is in the catalogue).

# YOUR CODE HERE
