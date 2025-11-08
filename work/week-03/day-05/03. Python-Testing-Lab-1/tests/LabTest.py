import unittest
from src.lab import (
    count_vowels, count_bob_occurrences, reverse_string,
    count_case, sort_words, is_palindrome
)

class TestLab(unittest.TestCase):

    # 1) Vowel Counter
    def test_count_vowels(self):
        cases = [
            ("azcbobobegghakl", 5),
            ("HeLLo", 2),
        ]
        for s, expected in cases:
            got = count_vowels(s)
            print(f"[vowels] {s!r} -> {got}")
            self.assertEqual(got, expected)

    # 2) 'bob' occurrences 
    def test_count_bob(self):
        cases = [
            ("azcbobobegghakl", 2),
            ("bobob", 2),
            ("hello", 0),
        ]
        for s, expected in cases:
            got = count_bob_occurrences(s)
            print(f"[bob] {s!r} -> {got}")
            self.assertEqual(got, expected)

    # 3) Reverse string
    def test_reverse_string(self):
        s = "Programming in Python"
        got = reverse_string(s)
        print(f"[reverse] {s!r} -> {got!r}")
        self.assertEqual(got, "nohtyP ni gnimmargorP")

    # 4) Case count
    def test_count_case(self):
        cases = [
            ("Hello World", {"UPPERCASE": 2, "LOWERCASE": 9}),
            ("A b ", {"UPPERCASE": 1, "LOWERCASE": 3}),
        ]
        for s, expected in cases:
            got = count_case(s)
            print(f"[case] {s!r} -> {got}")
            self.assertEqual(got, expected)

    # 5) Sort words
    def test_sort_words(self):
        cases = [
            ("without, hello, bag, world", "bag, hello, without, world"),
            ("Beta,  alpha , Gamma", "alpha, Beta, Gamma"),
        ]
        for s, expected in cases:
            got = sort_words(s)
            print(f"[sort] {s!r} -> {got!r}")
            self.assertEqual(got, expected)

    # 6) Palindrome
    def test_is_palindrome(self):
        cases = [
            ("racecar", True),
            ("hello", False),
            ("abba", True),
        ]
        for s, expected in cases:
            got = is_palindrome(s)
            print(f"[palindrome] {s!r} -> {got}")
            self.assertEqual(got, expected)

if __name__ == "__main__":
    unittest.main(verbosity=2)
