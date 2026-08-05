def count_vowels(s):
    """Return the number of vowels in the given string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

if __name__ == "__main__":
    test_string = "programming"
    result = count_vowels(test_string)
    print(f"Number of vowels in '{test_string}': {result}")
