str="abcabcbb"
sub=[]
for i in str:
    max_len=0
    if i not in sub:
        sub.append(i)
        max_len=max(max_len,len(sub))
        print(sub)
    else:
        sub.append(i)
        sub.pop(0)
print(max_len)