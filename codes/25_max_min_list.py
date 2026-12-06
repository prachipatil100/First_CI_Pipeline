"""Program 25: Find the maximum and minimum elements in a list."""

def find_max_min(numbers):
    """Return a tuple (maximum, minimum) without using max() or min()."""
    if not numbers:
        raise ValueError("List cannot be empty")

    maximum = numbers[0]
    minimum = numbers[0]

    for num in numbers[1:]:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num

    return (maximum, minimum)

if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Max and Min:", find_max_min(nums))
