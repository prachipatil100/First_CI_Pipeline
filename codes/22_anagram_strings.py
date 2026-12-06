"""Program 22: Check if two strings are anagrams."""

def is_anagram(first, second):
    """Return True if first and second are anagrams (ignoring case and spaces)."""
    clean_first = sorted(first.replace(" ", "").lower())
    clean_second = sorted(second.replace(" ", "").lower())
    return clean_first == clean_second

if __name__ == "__main__":
    s1 = input("Enter first string: ")
    s2 = input("Enter second string: ")
    print("Anagram:", is_anagram(s1, s2))
