# -----------------------------------------------------------------
# Challenge: 14_number_of_islands
# Prompt:
# You are given a 2D grid (list of lists) representing a map of '1's (land) and '0's (water).  
# An island is a group of connected '1's horizontally or vertically (not diagonally).  
# Write a function called `number_of_islands` that counts the number of islands in the grid.
#
# Example input:
# grid = [
#     ["1","1","0","0","0"],
#     ["1","1","0","0","0"],
#     ["0","0","1","0","0"],
#     ["0","0","0","1","1"]
# ]
#
# Example function call:
# number_of_islands(grid)  # returns 3
#
# Constraints:
# - The grid can be any size (MxN).
# - The grid contains only '1' or '0'.
# -----------------------------------------------------------------
def number_of_islands(grid):
    if not grid:
        return 0

    number_of_rows = len(grid)
    number_of_columns = len(grid[0])
    visited = set()

    def dfs(row_index, col_index):
        stack = [(row_index, col_index)]
        while stack:
            r, c = stack.pop()
            if (r, c) in visited:
                continue
            visited.add((r, c))
            for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < number_of_rows and 0 <= nc < number_of_columns:
                    if grid[nr][nc] == "1" and (nr, nc) not in visited:
                        stack.append((nr, nc))

    islands_count = 0
    for r in range(number_of_rows):
        for c in range(number_of_columns):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands_count += 1
                dfs(r, c)

    return islands_count
grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
]
print(number_of_islands(grid))

def test_large_grid(self):
        grid = [
            ["1","0","1","0","1"],
            ["0","1","0","1","0"],
            ["1","0","1","0","1"],
            ["0","1","0","1","0"]
        ]
print (print(number_of_islands(grid)))