# ticket_checker.py

age = int(input("Enter your age: "))

is_adult = age >= 18

print("Is adult:", is_adult)

adult_price = 1000
child_price = 500

if is_adult:
    print(f"Ticket Price: Ksh {adult_price}")
else:
    print(f"Ticket Price: Ksh {child_price}")