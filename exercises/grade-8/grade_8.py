# ============================================================
# Python 101 | Grade 8: Package Management and Virtual Environments
# ============================================================
# Instructions:
#   These exercises are mostly terminal-based rather than code-based.
#   Follow the steps in each comment and record your observations below.
#   Run this file with: python exercises/grade-8/grade_8.py
# ============================================================


# ------------------------------------------------------------
# Lesson 1: pip
# ------------------------------------------------------------

# Exercise 8.1
# In your terminal (with your venv active), run:
#   pip list
# How many packages are installed? Write your observation as a comment below.

# OBSERVATION:


# Exercise 8.2
# Install the requests package:
#   pip install requests
# Then run: pip show requests
# Record the version and homepage below as a comment.

# OBSERVATION:


# Exercise 8.3
# Import requests below and print its version.

import requests
# YOUR CODE HERE


# Exercise 8.4
# Uninstall requests:
#   pip uninstall requests -y
# Then try running this file again. What error do you get?
# Re-install it, then comment out this exercise once done.

# OBSERVATION:


# ------------------------------------------------------------
# Lesson 2: Virtual Environments
# ------------------------------------------------------------

# Exercise 8.5
# Create a brand new directory outside this repo and create a venv in it:
#   mkdir test-project && cd test-project
#   python -m venv .venv && source .venv/bin/activate
# Run pip list — record which packages are installed by default.

# OBSERVATION:


# Exercise 8.6
# Install pandas into your test-project venv.
# Deactivate and re-activate the venv for THIS repo.
# Confirm pandas is still available here (it should be from requirements.txt).

# OBSERVATION:


# ------------------------------------------------------------
# Lesson 3: uv
# ------------------------------------------------------------

# Exercise 8.7
# If you have uv installed, run: uv --version
# Record the version below. If not installed, follow the install steps
# in the course and come back.

# OBSERVATION:


# Exercise 8.8
# Create a new uv project:
#   uv init uv-test && cd uv-test
#   uv add requests
# Open pyproject.toml and record what the [project] section contains.

# OBSERVATION:


# ------------------------------------------------------------
# Lesson 4: Dependency Files
# ------------------------------------------------------------

# Exercise 8.9
# With your venv active in THIS repo, run:
#   pip freeze > my_freeze.txt
# Open my_freeze.txt and count the dependencies.
# How does it compare to requirements.txt in this repo?

# OBSERVATION:


# Exercise 8.10 (Challenge)
# Create a minimal pyproject.toml for a new fictional project.
# It should depend on requests and pandas, require Python 3.10+,
# and have pytest as a dev dependency.
# Write the contents as a multi-line string below.

minimal_pyproject = """
# YOUR TOML HERE
"""

print(minimal_pyproject)
