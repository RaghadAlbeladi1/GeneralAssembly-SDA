# -----------------------------------------------------------------
# Challenge: 05_multiply_by
# Prompt:
# Write a function called `multiply_by` that takes a list and
# a number, and returns the list of numbers multiplied by that number.
#
# Example function call:
#
# multiply_by([1, 2, 3], 5) => [5, 10, 15]
# -----------------------------------------------------------------

def multiply_by(numbers, factor):
    return list(map(lambda n: n * factor, numbers))

print ("c05",multiply_by([1, 2, 3], 5) )