# -----------------------------------------------------------------
# Challenge: 13_maze_escape
# Prompt:
# You are given a 2D list (`maze`) representing a rectangular maze, where:
# - 'S' represents the starting point,
# - 'E' represents the exit,
# - '0' represents an open path,
# - '1' represents a wall.
#
# Write a function called `maze_escape` that determines whether there is a path from 'S' to 'E'.  
# You can move up, down, left, or right, but cannot move diagonally.  
#
# The function should return True if a path exists, or False otherwise.
#
# Example input:
# maze = [
#     ['S', '0', '1', '0'],
#     ['1', '0', '1', '0'],
#     ['1', '0', '0', '0'],
#     ['1', '1', '1', 'E']
# ]
#
# Example function call:
# maze_escape(maze)  # returns True
#
# Constraints:
# - You may assume there is exactly one 'S' and one 'E' in the maze.
# - The maze may be any rectangular size.
# -----------------------------------------------------------------

def maze_escape(maze):
    from collections import deque
    number_of_rows = len(maze)
    number_of_columns = len(maze[0]) if number_of_rows > 0 else 0

    start_row = start_col = None
    for row_index in range(number_of_rows):
        for col_index in range(number_of_columns):
            if maze[row_index][col_index] == 'S':
                start_row, start_col = row_index, col_index
                break
        if start_row is not None:
            break

    if start_row is None:
        return False  

   
    queue = deque()
    queue.append((start_row, start_col))
    visited = set([(start_row, start_col)])

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        current_row, current_col = queue.popleft()

        if maze[current_row][current_col] == 'E':
            return True

        for delta_row, delta_col in directions:
            next_row = current_row + delta_row
            next_col = current_col + delta_col

            if 0 <= next_row < number_of_rows and 0 <= next_col < number_of_columns:
                if (next_row, next_col) not in visited and maze[next_row][next_col] != '1':
                    visited.add((next_row, next_col))
                    queue.append((next_row, next_col))
    return False

maze = [
    ['S', '0', '1', '0'],
    ['1', '0', '1', '0'],
    ['1', '0', '0', '0'],
    ['1', '1', '1', 'E']
]
print( maze_escape(maze)) 