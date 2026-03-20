# words=["flower","flow","flight","flour"]
words=list(map(str,input("Enter words separated by space: ").split()))
print("Before Sorting:",words)
words.sort()
print("After Sorting:",words)
count=0
# prefixes=list(zip(words[0],words[-1])) #it will pair the first and last words after sorting
# print(prefixes)
for a,b in zip(words[0],words[-1]):
    if a==b:
        count+=1
    else:
        break
print("Longest Common Prefix is:",words[0][:count])