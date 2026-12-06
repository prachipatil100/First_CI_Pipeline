"""Program 26: Find the sum of elements in a list without using sum()."""

def sum_of_list(numbers):
    """Return the sum of all numbers in the list using a loop."""
    total = 0
    for num in numbers:
        total += num
    return total

if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Sum:", sum_of_list(nums))
