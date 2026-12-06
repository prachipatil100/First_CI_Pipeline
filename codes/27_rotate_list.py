"""Program 27: Rotate a list to the right by k positions."""

def rotate_list(items, k):
    """Return a new list rotated right by k positions (left if k < 0)."""
    if not items:
        return []
    n = len(items)
    shift = k % n
    return items[-shift:] + items[:-shift]

if __name__ == "__main__":
    raw = input("Enter items separated by spaces: ").split()
    steps = int(input("Enter k: "))
    print("Rotated list:", rotate_list(raw, steps))
