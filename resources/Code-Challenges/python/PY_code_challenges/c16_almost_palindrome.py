# -----------------------------------------------------------------
# Challenge: 16_almost_palindrome
# Prompt:
# Write a function called `almost_palindrome` that accepts a single string
# and returns True if the string is:
#   1) A palindrome (reads the same forwards and backwards), OR
#   2) Can become a palindrome by removing **at most one character**.
#
# Ignore case and non-alphanumeric characters.
#
# Example function calls:
# almost_palindrome("racecar")      # returns True (already a palindrome)
# almost_palindrome("abca")         # returns True (remove 'c' -> 'aba')
# almost_palindrome("hello")        # returns False
# almost_palindrome("A man, a plan, a canal, Panama")  # returns True
#
# Hints:
# - Use string preprocessing to remove non-alphanumeric characters and lowercase everything.
# - Consider two-pointer technique (start and end) to check for palindrome.
# -----------------------------------------------------------------
def almost_palindrome(s):
    cleaned_chars = [ch.lower() for ch in s if ch.isalnum()]

    def is_palindrome_range(left_index, right_index):
        while left_index < right_index:
            if cleaned_chars[left_index] != cleaned_chars[right_index]:
                return False
            left_index += 1
            right_index -= 1
        return True

    left = 0
    right = len(cleaned_chars) - 1

    while left < right:
        if cleaned_chars[left] == cleaned_chars[right]:
            left += 1
            right -= 1
        else:
            skip_left = is_palindrome_range(left + 1, right)
            skip_right = is_palindrome_range(left, right - 1)
            return skip_left or skip_right

    return True 
for s in ["racecar", "abca", "hello", "A man, a plan, a canal, Panama"]:
    print(f"16) almost_palindrome({s!r}) ->", almost_palindrome(s))
