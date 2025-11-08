# src/lab.py

# 1. Vowel Counter
def count_vowels(s):
    counter = 0
    vowels = ['a', 'e', 'i', 'o', 'u']
    for char in s:
        if char.lower() in vowels:
            counter += 1
    return counter

# 2. String Occurrences of 'bob' 
def count_bob_occurrences(s):
    target = "bob"
    n = len(target)
    return sum(1 for i in range(len(s) - n + 1) if s[i:i+n] == target)

# 3. String Reversal
def reverse_string(s):
    return "".join(reversed(s))

# 4. Letter Case Counter 
def count_case(s):
    upper = 0
    lower = 0
    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower() or ch == " ":
            lower += 1
    return {"UPPERCASE": upper, "LOWERCASE": lower}

# 5. Alphabetical Sorting of Words
def sort_words(s):
    parts = [p.strip() for p in s.split(",")]
    parts = [p for p in parts if p]
    parts.sort(key=str.lower)
    return ", ".join(parts)

# 6. Palindrome Checker
def is_palindrome(s):
    return s == s[::-1]
