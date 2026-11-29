#!/bin/python3

# Task
#   You are given a string S.
#   Your task is to find the indices of the start and end of string k in S.
#
# Input Format
#   The first line contains the string S.
#   The second line contains the string k.
#
# Constraints
#   0 < len(S) < 100
#   0 < len(k) < len(S)
#
# Output Format
#   Print the tuple in this format: (start _index, end _index).
#   If no match is found, print (-1, -1).
#
# Sample Input
#   aaadaa
#   aa
#
# Sample Output
#   (0, 1)
#   (1, 2)
#   (4, 5)

# python3 finditer_with_pattern.py

import re

if __name__ == '__main__':
    s = input()
    k = input()
    
    # Wrapping k inside a positive lookahead (?=(...)) checks for k without advancing
    # past its characters, catching overlapping matches like (0, 1) and (1, 2)
    pattern = rf"(?=({re.escape(k)}))"
    
    matches = list(re.finditer(pattern, s))

    if not matches:
        print("(-1, -1)")
    else:
        k_len = len(k)
        for m in matches:
            
            # Gets the starting index in s of capturing group 1 ({re.escape(k)})
            start = m.start(1)
            
            end = start + k_len - 1
            print(f"({start}, {end})")
