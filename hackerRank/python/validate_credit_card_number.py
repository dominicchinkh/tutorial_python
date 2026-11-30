#!/bin/python3

# Validate N credit card numbers issued by ABCD Bank according to formatting and repetition rules.
#
# Rules for a valid ABCD Bank credit card number:
#   - Begins with 4, 5, or 6.
#   - Contains exactly 16 digits (0-9) overall.
#   - Uses only digits (0-9) and optional single hyphens '-' separating groups of 4 digits.
#   - Does not use spaces, underscores, or any other separators.
#   - Does not contain 4 or more consecutive repeated digits (including across hyphens).
#
# Input Format
#   First line: integer N (number of credit card numbers).
#   Next N lines: one credit card number per line.
#
# Constraints
#   0 < N < 100
#
# Output Format
#   For each card, print Valid or Invalid on its own line (without quotes).
#
# Sample Input
#   6
#   4123456789123456
#   5123-4567-8912-3456
#   61234-567-8912-3456
#   4123356789123456
#   5133-3367-8912-3456
#   5123 - 3567 - 8912 - 3456
#
# Sample Output
#   Valid
#   Valid
#   Invalid
#   Valid
#   Invalid
#   Invalid

# python3 validate_credit_card_number.py

import re

def is_valid(s):
    
    # r"^.*(?!(\d)\1{3}).*$" (Lookahead after .* - Buggy):
    #   Because .* is greedy and comes before the lookahead, the regex engine first 
    #   consumes the entire string up to the end ($). Then, sitting at the very end 
    #   of the string, (?!(\d)\1{3}) checks whether 4 repeated digits appear past 
    #   the end of the string. Since there are no characters left after $, the negative
    #   lookahead almost always succeeds - even on strings like "4444444444444444"

    if  re.match(r"^(?!.*(\d)\1{3}).*$", s.replace('-', '')) and \
        re.match(r"^(?:4|5|6)[0-9]{3}\-?[0-9]{4}\-?[0-9]{4}\-?[0-9]{4}$", s):
        return True
    
    return False

if __name__ == "__main__":
    n = int(input())

    for _ in range(n):
        print('Valid' if is_valid(input().strip()) else 'Invalid')
