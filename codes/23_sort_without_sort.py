"""Program 23: Sort a list in ascending order using Bubble Sort."""

def bubble_sort(numbers):
    """Return a new sorted list without modifying the original."""
    arr = list(numbers)  # copy so original list stays unchanged
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

if __name__ == "__main__":
    raw = input("Enter numbers separated by spaces: ")
    nums = [int(x) for x in raw.split()]
    print("Sorted list:", bubble_sort(nums))
