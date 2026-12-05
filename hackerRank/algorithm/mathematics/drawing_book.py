# HackerRank - Drawing Book (pageCount)
#
# Task:
# A book has n pages, starting with page 1 on the right side. Subsequent
# spreads show paired pages (2, 3), (4, 5), etc., with the last page possibly
# only on the front (left side if n is even, right side if n is odd). Turning
# one page at a time from either the front or the back, find the minimum number
# of page turns needed to reach target page p.
#
# Example:
#   n = 5, p = 3
#   - From front (page 1): 1 turn reaches spread (2, 3).
#   - From back (page 5): 1 turn reaches spread (2, 3).
#   Minimum turns = 1.
#
# Function Description:
#   pageCount(n: int, p: int) -> int
#   - n: total number of pages in the book
#   - p: page number to turn to
#
# Input Format:
#   Line 1: integer n (number of pages)
#   Line 2: integer p (page to turn to)
#
# Constraints:
#   - 1 <= n <= 10^5
#   - 1 <= p <= n
#
# Sample Input 0:
#   6
#   2
#
# Sample Output 0:
#   1

# python3 drawing_book.py

# Every full page turn advances by **2 page numbers** from the front (`1` -> `(2, 3)` 
# -> `(4, 5)` -> ...) and steps backward by **2 page numbers** from the end (`n` -> 
# `(n-2, n-1)` -> ...)

# Turns from front:
#   `p // 2` (for example, `p = 1` -> `0`, `p = 2` or `3` -> `1`)

# Turns from back:
#   `(n // 2) - (p // 2)` (even when `n` is odd like `5`, `5 // 2 == 2`, and turning 
#   to `p = 3` takes `2 - 1 = 1` turn; when `n = 6` and `p = 2`, `(6 // 2) - (2 // 2) = 
#   3 - 1 = 2` turns from back vs. `1` from front)

def pageCount(n: int, p: int) -> int:
    from_front = p // 2
    from_back  = (n // 2) - (p // 2)
    return min(from_front, from_back)

if __name__ == "__main__":
    n = int(input().strip())
    p = int(input().strip())
    print(pageCount(n, p))
