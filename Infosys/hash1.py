"""Problem 2 — First non-repeating character (Easy)

Statement: Given string s, return the index of its first non-repeating character. If none exist return -1.
Hint: Count frequencies, then scan s again to find first char with freq 1."""
string=input().strip()
def first_non_repeating_char_index(s):
    counter={}
    for i in s:
        counter[i]=counter.get(i,0)+1
    print(counter)
    for i in range(len(s)):
        if counter[s[i]]==1:
            return i
    return -1
print("First non repeating index :",first_non_repeating_char_index(string))

#We can do it using collections.Counter as well and also using enumerate to get index and char both,its in Hashing /firstnonrep.py