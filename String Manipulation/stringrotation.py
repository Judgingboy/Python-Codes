"""Check if Two Strings are Rotations
Problem:

Given two strings s1 and s2, check if s2 is a rotation of s1.

Examples:
Input: s1 = "waterbottle", s2 = "erbottlewat"
Output: True

Input: s1 = "hello", s2 = "lohel"
Output: True

Input: s1 = "abcde", s2 = "abced"
Output: False

Hint:

If s2 is a rotation of s1, then:

s2 in (s1 + s1)


Example:
"waterbottle" + "waterbottle" → "waterbottlewaterbottle"
Contains "erbottlewat" → True

This tests:

Pattern detection

Efficient string search

Logic clarity"""

def is_rotation(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    # trick: s2 must be a substring of s1+s1 if it's a rotation
    return s2 in (s1 + s1)

# Example / quick tests
print(is_rotation("waterbottle", "erbottlewat"))  # -> True
print(is_rotation("hello", "lohel"))               # -> True
print(is_rotation("abcde", "abced"))               # -> False
print(is_rotation("", ""))                         # -> True (empty is rotation of empty)
