# =========================================
# Exercise 4: Primitive Quiz
# =========================================

# Predefined answer
answer = "Paris"

# Check the answer
if answer.lower() == "paris":
    print("Correct!")
else:
    print("Wrong!")

# =========================================
# Exercise 5: Days of Month
# =========================================

months = {
    1: 31, 2: 28, 3: 31, 4: 30,
    5: 31, 6: 30, 7: 31, 8: 31,
    9: 30, 10: 31, 11: 30, 12: 31
}

# Predefined month and leap year
month = 2          # Example: February
leap_year = "yes"  # Example: It's a leap year

if month not in months:
    print("Invalid month")
elif month == 2:
    if leap_year.lower() == "yes":
        print("29 days")
    else:
        print("28 days")
else:
    print(f"{months[month]} days")