def count_vowels(s):
    """Return the number of vowels in the given string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)

def count_consonants(s):
    """Return the number of consonants in the given string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char.isalpha() and char not in vowels)

if __name__ == "__main__":
    test_string = "programming"
    print(f"Number of vowels in '{test_string}': {count_vowels(test_string)}")
    print(f"Number of consonants in '{test_string}': {count_consonants(test_string)}")
