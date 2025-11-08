# -----------------------------------------------------------------
# Challenge: 04_reverse_upcase_string
# Prompt:
# Write a function called reverseUpcaseString that accepts a 
# single string argument, then returns the string with its characters 
# in reverse order and converts all characters to uppercase.
# 
# Examples:
# reverse_upcase_string("SEI Rocks!"); //=> "!SKCOR IES"
# -----------------------------------------------------------------

def reverse_upcase_string(text):
    reversedtext = text[::-1]
    uppertext = reversedtext.upper()
    return uppertext
print(reverse_upcase_string("SEI Rocks!"))   
