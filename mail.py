"""
rahul@hackerrank.com -> True
rahul_@hackerrank.com -> True
rahul_0@hackerrank.com -> True
rahul0@hackerrank.com -> False
rahul@gmail.com -> False
_1@hackerrank.com -> True
_rahul@hackerrank.com -> True

Docstring for mail
"""

s=input().strip()
stack=[]
count=0
for i in s:
    if i=='@':
        break
    else:
        count+=1
        stack.append(i)
name=''.join(stack)
for i in range(len(name)):
    if name[i].isdigit() and name[i-1]=='_':
        print(True)
        break
