# -----------------------------------------------------------------
# Challenge: 09_largest
# Prompt:
# Write a function named `largest` that takes a list of numbers as an 
# argument and returns the largest number in that list.
# 
# For example:
# largest([1, 2, 3, 4, 0])  # returns 4
# largest([10, 4, 2, 231, 91, 54])  # returns 231
# -----------------------------------------------------------------

def largest(nums):
    if not nums:
        raise ValueError("nums must not be empty")

    current_maximum = nums[0]
    for number in nums[1:]:
        if number > current_maximum:
            current_maximum = number
    return current_maximum
print (largest([1, 2, 3, 4, 0])) #same result is 4 yaaay