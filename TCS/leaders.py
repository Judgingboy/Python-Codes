def leaders(arr):
    n=len(arr)
    max=arr[n-1]
    leaders=[max]
    for i in range(n-2,-1,-1):
        if arr[i]>=max:
            max=arr[i]
            leaders.append(max)
    return leaders[::-1]

n=int(input().strip())
arr=list(map(int,input().strip().split()))
result=leaders(arr)
print(*result)