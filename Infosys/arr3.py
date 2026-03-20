"""You have a array you need to perform the given task:
1. If the array length is greater than 1 then take any two
numbers which are X != Y and remove X and Y
2. Else take X and remove X
Count the minimum number of step to remove all element
from list.
I/P:12
0/P: 1

I/P: 22
0/P: 2

I/P:22331
O/P-3 (2,1)(2,3)(3)"""

arr=list(map(int, input().strip()))
arr.sort()
count=0
while len(arr)>0:
    if arr[0]!=arr[-1]:
        arr.pop(0)
        arr.pop() #remove last element

    else:
        arr.pop(0)
    count+=1
print(count)
