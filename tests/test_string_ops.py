import unittest
from src.package_creation_tutorial.string_ops import reverse_string
from src.package_creation_tutorial.string_ops import count_vowels
from src.package_creation_tutorial.string_ops import capitalize_words


class TestStringOps(unittest.TestCase):
    
    def test_reverse_string(self):
        """Test the reverse_string function."""
        self.assertEqual(reverse_string("hello"), "olleh")
        self.assertEqual(reverse_string("python"), "nohtyp")
        
    def test_count_vowels(self):
        """Test the count_vowels function."""
        self.assertEqual(count_vowels("hello"), 2)
        self.assertEqual(count_vowels("AEIOU"), 5)
        
    def test_capitalize_words(self):
        """Test the capitalize_words function."""
        # Fix 1: Expect both words to be returned
        self.assertEqual(capitalize_words("hello world"), "Hello World")
        
        # Fix 2: Expect capitalized results here too
        self.assertEqual(capitalize_words("python programming"), "Python Programming")
if __name__ == '__main__':
    unittest.main()