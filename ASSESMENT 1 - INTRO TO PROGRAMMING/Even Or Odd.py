# =========================================
# Exercise: Even/Odd Checker

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def main():
    # Predefined number for automatic testing
    number = 42
    result = check_even_odd(number)
    print(result)

if __name__ == "__main__":
    main()