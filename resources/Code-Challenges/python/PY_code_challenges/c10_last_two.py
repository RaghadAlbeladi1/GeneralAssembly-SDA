# -----------------------------------------------------------------
# Challenge: 10_last_two
# Prompt:
# Write a function that accepts a list of strings that represent the 
# names of foods and returns the last two food items in the list
# Hint:  Use the slice operator to select the last two foods - what does the slice operator return?
# For example:
# last_two(["banana", "peanut butter", "jelly", "bread", "pizza"])  => prints: ["bread", "pizza"]
# last_two(["tomatoes"])  => returns: ["tomatoes"]
# -----------------------------------------------------------------

def last_two(foods):
     return foods[-2:]
print (last_two(["banana", "peanut butter", "jelly", "bread", "pizza"])) #pizza and bread its true
