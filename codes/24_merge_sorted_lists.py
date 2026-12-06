"""Program 24: Merge two already-sorted lists into one sorted list."""

def merge_sorted_lists(list1, list2):
    """Merge two sorted lists and return a new sorted list."""
    merged = []
    i = 0
    j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Append any remaining elements
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged

if __name__ == "__main__":
    l1 = [int(x) for x in input("Enter first sorted list: ").split()]
    l2 = [int(x) for x in input("Enter second sorted list: ").split()]
    print("Merged list:", merge_sorted_lists(l1, l2))
