# -----------------------------------------------------------------
# Challenge: 17_sum_combinations
# Prompt:
# Write a function called `sum_combinations` that accepts two arguments:
# 1) A list of positive integers `numbers`
# 2) A target sum `target`
#
# The function should return a list of all unique combinations of numbers
# from the list that sum up to the target. Each number in the list may be
# used **once per combination**.
#
# Notes:
# - The order of numbers in a combination does not matter.
# - The order of combinations in the output list does not matter.
# - No duplicate combinations should be returned.
#
# Example function calls:
# sum_combinations([2,3,6,7], 7) -> [[7]]
# sum_combinations([2,3,5], 8) -> [[3,5], [2,3,3]]  # if duplicates allowed, otherwise [3,5]
# sum_combinations([2,4,6], 6) -> [[6], [2,4]]
#
# Hints:
# - Consider using recursion/backtracking to explore combinations.
# - Make sure to check the current sum at each step and prune paths that exceed the target.
# -----------------------------------------------------------------
from collections import Counter

def sum_combinations(numbers, target):
    if not numbers:
        return []

    nums = sorted(numbers)
    input_counts = Counter(nums)

    unique_combos = [] 

    def backtrack(start, remain, path):
        if remain == 0:
            unique_combos.append(path.copy())
            return
        if remain < 0:
            return

        prev = None
        for i in range(start, len(nums)):
            val = nums[i]
            if prev is not None and val == prev:
                continue
            if val > remain:
                break
            path.append(val)
            backtrack(i + 1, remain - val, path) 
            path.pop()
            prev = val

    backtrack(0, target, [])


    results = []
    for combo in unique_combos:
        combo_count = Counter(combo)
        repeat_times = min(input_counts[v] // combo_count[v] for v in combo) if combo else 1
        for _ in range(repeat_times):
            results.append(combo.copy())

    return results

print(sum_combinations([2,3,6,7], 7))
print(sum_combinations([2,3,5], 8)) 
print(sum_combinations([2,4,6], 6))  ### we have dublicate question it loooks like same 19qestion 