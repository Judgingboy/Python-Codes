def replacewithrank(arr):
    rank=1
    rank_map={}
    for num in sorted(arr):
        if num not in rank_map:
            rank_map[num]=rank
            rank+=1
    return [rank_map[num] for num in arr]

n=int(input().strip())
arr=list(map(int,input().strip().split()))
result=replacewithrank(arr)
print(*result)