# ============================================================
# Python 101 | Grade 9: Extras — Polars
# ============================================================
# Instructions:
#   Make sure polars is installed: pip install polars
#   The sample data file is at: resources/employees.csv
#   Run this file with: python exercises/grade-9/grade_9_polars.py
# ============================================================

import polars as pl


# ------------------------------------------------------------
# Getting Started
# ------------------------------------------------------------

# Exercise 9L.1
# Load resources/employees.csv into a Polars DataFrame.
# Print its shape and column names.

# YOUR CODE HERE


# Exercise 9L.2
# Print the first 5 rows and the schema (column names and types).

# YOUR CODE HERE


# ------------------------------------------------------------
# Selecting and Filtering
# ------------------------------------------------------------

# Exercise 9L.3
# Filter to only Engineering employees earning more than 70000.

# YOUR CODE HERE


# Exercise 9L.4
# Select only the firstname and salary columns for all employees,
# sorted by salary descending.

# YOUR CODE HERE


# ------------------------------------------------------------
# Adding and Transforming Columns
# ------------------------------------------------------------

# Exercise 9L.5
# Add a tax column (20% of salary) and a net_salary column
# using with_columns.

# YOUR CODE HERE


# Exercise 9L.6
# Rename the column "firstname" to "first_name".

# YOUR CODE HERE


# ------------------------------------------------------------
# Grouping and Aggregation
# ------------------------------------------------------------

# Exercise 9L.7
# Group by department and return headcount, average salary, and total salary.
# Sort by average salary descending.

# YOUR CODE HERE


# Exercise 9L.8
# Filter to employees hired after 2020-01-01 and group by department,
# returning the count of recent hires per department.
# Tip: cast the hiredate column to a Date type first, or filter as a string.

# YOUR CODE HERE


# ------------------------------------------------------------
# Lazy API
# ------------------------------------------------------------

# Exercise 9L.9
# Rewrite Exercise 9L.7 using the lazy API (pl.scan_csv → .collect()).
# Print the result.

# YOUR CODE HERE


# Exercise 9L.10 (Challenge)
# Write a single lazy query that:
#   1. Reads resources/employees.csv
#   2. Filters to salary > 60000
#   3. Adds a net_salary column (salary * 0.8)
#   4. Groups by department with avg net_salary
#   5. Sorts by avg net_salary descending
#   6. Collects and prints the result

# YOUR CODE HERE
