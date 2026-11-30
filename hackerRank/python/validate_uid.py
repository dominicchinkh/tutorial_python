#!/bin/python3

# ABCXYZ company has up to 100 employees and needs a validator for randomly generated employee
# unique identification numbers (UIDs).
#
# Validation Rules for a Valid UID:
#   - Contains at least 2 uppercase English letters.
#   - Contains at least 3 digits (0-9).
#   - Contains only alphanumeric characters (a-z, A-Z, and 0-9).
#   - Has no repeating characters.
#   - Has a length of exactly 10 characters.
#
# Input Format
#   First line: integer T (number of test cases).
#   Next T lines: each contains a candidate UID string.
#
# Output Format
#   For each test case, print Valid or Invalid on its own line (without quotes).
#
# Sample Input
#   2
#   B1CD102354
#   B1CDEF2354
#
# Sample Output
#   Invalid
#   Valid

# python3 validate_uid.py

def is_valid_uid(uid: str) -> bool:
    if len(uid) != 10:
        return False

    seen = set()
    upper_count = 0
    digit_count = 0

    for ch in uid:
        if not ch.isalnum() or ch in seen:
            return False
        seen.add(ch)

        if ch.isupper():
            upper_count += 1
        elif ch.isdigit():
            digit_count += 1

    return upper_count >= 2 and digit_count >= 3
    
if __name__ == "__main__":
    n = int(input())
    
    for _ in range(n):
        print('Valid' if is_valid_uid(input()) else 'Invalid')
