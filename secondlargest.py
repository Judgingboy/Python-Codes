n = int(input())
arr = list(map(int, input().split()))
first = second = float('-inf') #init to -infinity
for num in arr:
    if num > first:
        second = first
        first = num
    elif num > second and num != first:
        second = num
print(second)