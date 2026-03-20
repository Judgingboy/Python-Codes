from collections import Counter
s = "leetcode"
count = Counter(s)
print(count)
for i, ch in enumerate(s):
    if count[ch] == 1:
        print(i)
        break

