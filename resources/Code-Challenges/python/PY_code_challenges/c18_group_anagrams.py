# -----------------------------------------------------------------
# Challenge: 18_group_anagrams
# Prompt:
# Write a function called `group_anagrams` that accepts a list of strings
# and returns a list of lists, where each sublist contains words that are
# anagrams of each other.
#
# Example function call:
# group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
#
# Expected output:
# [
#   ["eat", "tea", "ate"],
#   ["tan", "nat"],
#   ["bat"]
# ]
#
# Notes:
# - The order of the groups or the order of words inside each group does not matter.
# - Consider using a dictionary to group words by a key representing their letters.
# - Hint: Sorting the characters in a word can help identify anagrams.
# -----------------------------------------------------------------

def group_anagrams(words):
    groups_by_key = {}
    for word in words:
        key = tuple(sorted(word))
        if key not in groups_by_key:
            groups_by_key[key] = []
        groups_by_key[key].append(word)

    return list(groups_by_key.values())
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(words))