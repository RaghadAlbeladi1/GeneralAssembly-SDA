# -----------------------------------------------------------------
# Challenge: 20_compress_string
# Prompt:
# Write a function called `compress_string` that takes a string as input
# and returns a "compressed" version of the string where consecutive
# repeated characters are replaced by the character followed by the count.
#
# Only compress if the count is greater than 1. Single characters remain unchanged.
#
# Examples:
# compress_string("aaabbc")  -> "a3b2c"
# compress_string("abcd")    -> "abcd"
# compress_string("wwwwaaadexxxxx") -> "w4a3dex5"
#
# Notes:
# - The input string may contain letters, digits, and symbols.
# - Case-sensitive: 'a' and 'A' are different characters.
# - Do not use any external libraries.
# -----------------------------------------------------------------
def compress_string(s):
    if not s:
        return ""
    compressed_parts = []
    current_char = s[0]
    current_count = 1

    for index in range(1, len(s)):
        char = s[index]
        if char == current_char:
            current_count += 1
        else:
            if current_count > 1:
                compressed_parts.append(f"{current_char}{current_count}")
            else:
                compressed_parts.append(current_char)
            current_char = char
            current_count = 1
    if current_count > 1:
        compressed_parts.append(f"{current_char}{current_count}")
    else:
        compressed_parts.append(current_char)

    return "".join(compressed_parts)
for s in ["aaabbc", "abcd", "wwwwaaadexxxxx"]:
    print(f"20) compress_string({s!r}) ->", compress_string(s))