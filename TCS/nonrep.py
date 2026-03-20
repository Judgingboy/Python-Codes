def nonrepeating(arr):
    freq={}
    for i in arr:
        freq[i]=freq.get(i,0)+1
    result=[]
    for i in arr:
        if freq[i]==1:
            result.append(i)
    return result
arr=list(map(int,input().strip().split()))
result=nonrepeating(arr)
if result:
    print(*result)
else:
    print(-1)

