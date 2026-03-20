"""
Docstring for String Manipulation.mininsertion
Dry runs (your examples)

s = "abac"

Match sequence:

match a at p=0 -> p=1

match b at p=1 -> p=2

need a: p=2 → c (mismatch) -> p=3 → a (match) -> p=4

need c: p=4 → b (mismatch) -> p=5 → c (match) -> p=6

p = 6 → already multiple of 3 → L = 6

insertions = 6 - 4 = 2

s = "a"

match a at p=0 -> p=1

p = 1 → next multiple of 3 is 3 → L = 3

insertions = 3 - 1 = 2

s = "aa"

match first a at p=0 -> p=1

for second a: p=1 → b (mismatch) p=2 → c (mismatch) p=3 → a (match) p=4

p = 4 → next multiple of 3 is 6 → L = 6

insertions = 6 - 2 = 4

Matches exactly what you described.

"""

