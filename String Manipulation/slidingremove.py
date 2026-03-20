"""Problem:

You are given a string s and a substring part.
Remove all occurrences of part from s repeatedly until it no longer appears.

Example:
Input:
s = "daabcbaabcbc"
part = "abc"

Process:

Output: "dab"

Hint:

You can:

Use a stack-like approach, OR

Use find() in a loop (slower but works), OR

Check the last few characters of the stack each time.

This problem checks:

Sliding window idea

Pattern recognition

String building efficiently"""


s = input("Enter the main string: ").strip()
part = input("Enter the substring to remove: ").strip()
# print("Debug string:", repr(s))   # <-- ADD THIS LINE
# print("DEBUG part =", repr(part))   # <-- ADD THIS LINE
stack = []
m= len(part)

for ch in s:
    stack.append(ch)
    if len(stack) >= m and ''.join(stack[-m:]) == part:
        del stack[-m:]

result = ''.join(stack)
print("String after removing all occurrences of part:", result)
