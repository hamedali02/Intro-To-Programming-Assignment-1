# Automated password check example

correct_password = "12345"
attempts = 5

# Predefined password attempts for testing
password_attempts = ["11111", "22222", "12345"]  # Example: first 2 wrong, last correct

for password in password_attempts:
    if password == correct_password:
        print("Access granted")
        break
    else:
        attempts -= 1
        print("Wrong password. Attempts left:", attempts)
else:
    # Runs if loop completes without break
    if attempts == 0:
        print("Authorities alerted!")
