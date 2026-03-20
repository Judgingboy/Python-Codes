"""Problem:
Given a string s, return the string after removing all adjacent duplicate characters repeatedly until no duplicates remain.

Example:
Input:  "abbaca"
Step 1: a**bb**aca → aaca
Step 2: aa**c**a → ca
Output: "ca"


This is a stack-based string manipulation problem. Extremely common."""




input=(input("Enter the string: "))
duplicates_removed = []
for char in input:    
    if duplicates_removed and  char == duplicates_removed[-1]:
        duplicates_removed.pop()
    else:
        duplicates_removed.append(char)
result = ''.join(duplicates_removed)
print("String after removing adjacent duplicates:", result)