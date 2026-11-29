#!/bin/python3

# CSS colors are defined using a hexadecimal (HEX) notation for the combination of Red,
# Green, and Blue color values (RGB).
#
# Specifications of HEX Color Code
#   - It must start with a '#' symbol.
#   - It can have 3 or 6 digits.
#   - Each digit is in the range of 0 to F. (1, 2, 3, 4, 5, 6, 7, 8, 9, 0, A, B, C, D, E and F).
#   - A - F letters can be lower case. (a, b, c, d, e and f are also valid digits).
#
# Examples
#   Valid Hex Color Codes
#     #FFF
#     #025
#     #F0A1FB
#
#   Invalid Hex Color Codes
#     #fffabg
#     #abcf
#     #12365erff
#
# You are given N lines of CSS code. Your task is to print all valid Hex Color Codes, in order
# of their occurrence from top to bottom.
#
# CSS Code Pattern
#   Selector
#   {
#       Property: Value;
#   }
#
# Input Format
#   The first line contains N, the number of code lines.
#   The next N lines contains CSS Codes.
#
# Constraints
#   0 < N < 50
#
# Output Format
#   Output the color codes with '#' symbols on separate lines.
#
# Sample Input
#   11
#   #BED
#   {
#       color: #FfFdF8; background-color:#aef;
#       font-size: 123px;
#       background: -webkit-linear-gradient(top, #f9f9f9, #fff);
#   }
#   #Cab
#   {
#       background-color: #ABC;
#       border: 2px dashed #fff;
#   }
#
# Sample Output
#   #FfFdF8
#   #aef
#   #f9f9f9
#   #fff
#   #ABC
#   #fff

# python3 hex_color_code.py

import re

# #:
#   Matches a literal # character at the start of the hex code.

# [0-9a-fA-F]{3}:
#   Matches the first 3 valid hexadecimal digits (0-9, lowercase a-f, or uppercase 
#   A-F)

# (?:[0-9a-fA-F]{3})?:
#   A non-capturing group (?:...) with an optional ? (0 or 1 occurrence) matching 3 
#   more hex digits—allowing a 6-digit hex code total without adding an extra capture 
#   group to findall()

# (?=[^{}]*\}):
#   A positive lookahead (zero-width assertion) that checks ahead without consuming 
#   characters: from the current position, there must be zero or more non-brace 
#   characters ([^{}]*) followed by a closing brace }

PATTERN = re.compile(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?(?=[^{}]*\})")

if __name__ == "__main__":
    n = int(input())
    css = "\n".join(input() for _ in range(n))
    
    matches = PATTERN.findall(css)
    if matches:
        print("\n".join(matches))
