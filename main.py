from src.package_creation_tutorial.string_ops import reverse_string
from src.package_creation_tutorial.string_ops import count_vowels
from src.package_creation_tutorial.string_ops import capitalize_words
def main():
    """
    Main function to demonstrate the string operations.
    """
    test_string: str = "hello world"
    
    print(f"Original string: {test_string}")
    print(f"revers string: {reverse_string(test_string)}")
    print(f"Vowel count: {count_vowels(test_string)}")
    print(f"Capitalized: {capitalize_words(test_string)}")
    print("Hi! PARIS")
if __name__ == "__main__":
    main()