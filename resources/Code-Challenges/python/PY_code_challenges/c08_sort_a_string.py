# -----------------------------------------------------------------
# Challenge: 08_sort_a_string
# Prompt:
# Create a function that takes a string and returns the string with the letters in 
# alphabetical order (ie. `hello` becomes `ehllo`). You can safely assume the string 
# will only contain letters.
# 
# You'll need to use a couple of built in functions to alphabetize a string. 
# Try to avoid looking up the exact answer and look at built in functions for
# lists and strings instead.
# 
# ```
# Give me a string to alphabetize
# supercalifragilisticexpialidocious
# Alphabetized: aaacccdeefgiiiiiiillloopprrssstuux
# ```
# -----------------------------------------------------------------
def sort_a_string(s: str):
    s = s.lower()
    result = ""
    for ch in sorted(s):
        result += ch
    return result
if __name__ == "__main__":
    word = input("Give me a string to alphabetize\n")
    print("Alphabetized:", sort_a_string(word)) #grear :) it work


