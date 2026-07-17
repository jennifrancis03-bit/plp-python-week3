# PLP Python Week 3 Assignment

This repository contains solutions for the Week 3 Python assignment.

## Files

### name_greeter.py
Splits a user's full name using `.split()` and greets them by their first name. If only one name is entered, it asks the user to enter their full name.

### bug_hunt.py
Fixes three bugs in the provided program and includes `# BUG:` comments explaining each correction.

### ticket_checker.py
Checks whether the user is an adult using a Boolean expression and displays the correct ticket price.

### screenshots/
Contains screenshots showing the successful execution of all three programs.

## Reflection

The bug that took the longest to find was the last one because the program accepted the age as text instead of a number. The error message **TypeError: can only concatenate str (not "int") to str** made it clear that I needed to convert the input into an integer using `int()`.
