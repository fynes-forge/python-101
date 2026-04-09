# ============================================================
# Python 101 | Grade 9: Extras — Pandas
# ============================================================
# Instructions:
#   Make sure pandas is installed: pip install pandas
#   The sample data file is at: resources/employees.csv
#   Run this file with: python exercises/grade-9/grade_9_pandas.py
# ============================================================

import pandas as pd


# ------------------------------------------------------------
# Getting Started
# ------------------------------------------------------------

# Exercise 9P.1
# Load resources/employees.csv into a DataFrame.
# Print its shape and column names.

# YOUR CODE HERE


# Exercise 9P.2
# Print the first 5 rows, then the last 3 rows.
# Print a summary using df.info() and df.describe().

# YOUR CODE HERE


# ------------------------------------------------------------
# Selecting and Filtering
# ------------------------------------------------------------

# Exercise 9P.3
# Filter the DataFrame to only show employees in Engineering.

# YOUR CODE HERE


# Exercise 9P.4
# Filter to employees in Finance OR HR with a salary above 60000.

# YOUR CODE HERE


# Exercise 9P.5
# Select only the firstname and salary columns for all Engineering employees.

# YOUR CODE HERE


# ------------------------------------------------------------
# Adding and Modifying Columns
# ------------------------------------------------------------

# Exercise 9P.6
# Add a tax column (20% of salary) and a net_salary column.
# Print the first 5 rows to confirm.

# YOUR CODE HERE


# Exercise 9P.7
# Apply a 5% salary increase to all Engineering employees.
# Print the Engineering rows before and after.

# YOUR CODE HERE


# ------------------------------------------------------------
# Grouping and Aggregation
# ------------------------------------------------------------

# Exercise 9P.8
# Group by department and calculate the average salary per department.
# Sort by average salary descending and print the result.

# YOUR CODE HERE


# Exercise 9P.9
# Group by department and return: headcount, average salary, total salary.
# Use named aggregations (.agg with aliases).

# YOUR CODE HERE


# ------------------------------------------------------------
# Sorting and Output
# ------------------------------------------------------------

# Exercise 9P.10
# Sort the full DataFrame by salary descending.
# Write the result to a new CSV file called sorted_employees.csv.

# YOUR CODE HERE


# Exercise 9P.11 (Challenge)
# Find the highest-paid employee in each department.
# Tip: use groupby + idxmax, or sort then groupby first.

# YOUR CODE HERE
