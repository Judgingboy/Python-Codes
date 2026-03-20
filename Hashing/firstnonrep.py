"""Problem 2 — First non-repeating character (Easy)

Statement: Given string s, return the index of its first non-repeating character. If none exist return -1.
Hint: Count frequencies, then scan s again to find first char with freq 1."""

from collections import Counter;
s=input().strip()

def first_non_repeating_char_index(s):
    freq=Counter(s)
    print(freq)
    print(dict(enumerate(s)))
    for i,ch in enumerate(s):
        if freq[ch]==1:
            return i
print("First non repeating index :",first_non_repeating_char_index(s))