<img width="695" height="451" alt="Screenshot 2026-07-17 112352" src="https://github.com/user-attachments/assets/041147ce-27cb-416d-b6bf-ec6e409b4cdb" />
<img width="691" height="437" alt="Screenshot 2026-07-17 112320" src="https://github.com/user-attachments/assets/b7ac8a09-c73e-431e-8feb-63b1bfce97c1" />
<img width="683" height="478" alt="Screenshot 2026-07-17 112219" src="https://github.com/user-attachments/assets/b2270af2-bda3-4b42-a653-768d40c21be0" />
<img width="685" height="440" alt="Screenshot 2026-07-17 112143" src="https://github.com/user-attachments/assets/71b1166c-2d00-43c9-94b9-de7f3e764e1b" />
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
