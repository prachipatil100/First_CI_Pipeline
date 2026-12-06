"""Program 30: Convert a decimal integer to binary without using bin()."""

def decimal_to_binary(number):
    """Convert a non-negative integer to a binary string using division by 2."""
    if number < 0:
        raise ValueError("Number must be non-negative")
    if number == 0:
        return "0"

    bits = []
    n = number
    while n > 0:
        bits.append(str(n % 2))
        n //= 2

    return "".join(reversed(bits))

if __name__ == "__main__":
    num = int(input("Enter a non-negative integer: "))
    print("Binary:", decimal_to_binary(num))
