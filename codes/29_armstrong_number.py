"""Program 29: Check if a number is an Armstrong number."""

def is_armstrong(number):
    """Return True if number is an Armstrong number, False otherwise."""
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == number

if __name__ == "__main__":
    num = int(input("Enter an integer: "))
    print("Is Armstrong:", is_armstrong(num))
