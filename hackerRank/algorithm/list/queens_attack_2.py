#!/bin/python3

"""
Queen's Attack II

You will be given a square chess board with one queen and a number of obstacles placed on it.
Determine how many squares the queen can attack.

A queen is standing on an n x n chessboard. The chess board's rows are numbered from 1 to n,
going from bottom to top. Its columns are numbered from 1 to n, going from left to right.
Each square is referenced by a tuple, (r, c), describing the row, r, and column, c, where the
square is located.

The queen is standing at position (r_q, c_q). In a single move, she can attack any square in
any of the eight directions (left, right, up, down, and the four diagonals). Obstacles on the
chessboard each prevent the queen from attacking any square beyond it on that path.

Function Description:
Complete the queensAttack function.

Parameters:
- int n: the number of rows and columns in the board
- int k: the number of obstacles on the board
- int r_q: the row number of the queen's position
- int c_q: the column number of the queen's position
- int obstacles[k][2]: each element is an array of 2 integers, the row and column of an obstacle

Returns:
- int: the number of squares the queen can attack

Constraints:
- 0 < n <= 10^5
- 0 <= k <= 10^5
- A single cell may contain more than one obstacle.
- There will never be an obstacle at the position where the queen is located.

Subtasks:
- 30% of maximum score: 0 < n <= 100, 0 <= k <= 100
- 55% of maximum score: 0 < n <= 1000, 0 <= k <= 10^5

Sample Input 0:
4 0
4 4

Sample Output 0:
9
"""

# OUTPUT_PATH=/dev/stdout python3 queens_attack_2.py

import os

def queensAttack(n: int, k: int, r_q: int, c_q: int, obstacles: list[list[int]]) -> int:
    
    # Maximum steps to the board boundary in each of the 8 directions (1-indexed)
    up         = n - r_q
    down       = r_q - 1
    left       = c_q - 1
    right      = n - c_q
    up_left    = min(up, left)
    up_right   = min(up, right)
    down_left  = min(down, left)
    down_right = min(down, right)

    for r_o, c_o in obstacles:
        dr = r_o - r_q
        dc = c_o - c_q

        if dc == 0:  # Same column (vertical)
            if dr > 0:
                up = min(up, dr - 1)
            else:
                down = min(down, -dr - 1)

        elif dr == 0:  # Same row (horizontal)
            if dc > 0:
                right = min(right, dc - 1)
            else:
                left = min(left, -dc - 1)

        elif abs(dr) == abs(dc):  # On one of the two diagonals
            dist = abs(dr) - 1
            
            if dr > 0 and dc < 0:
                up_left = min(up_left, dist)

            elif dr > 0 and dc > 0:
                up_right = min(up_right, dist)

            elif dr < 0 and dc < 0:
                down_left = min(down_left, dist)

            else:  # dr < 0 and dc > 0
                down_right = min(down_right, dist)

    return up + down + left + right + up_left + up_right + down_left + down_right

if __name__ == '__main__':
    with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
        n, k     = map(int, input().rstrip().split())
        r_q, c_q = map(int, input().rstrip().split())

        obstacles = []
        for _ in range(k):
            obstacles.append(list(map(int, input().rstrip().split())))

        result = queensAttack(n, k, r_q, c_q, obstacles)
        fptr.write(str(result) + '\n')
