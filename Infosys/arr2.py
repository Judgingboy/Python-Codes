"""
This is using Circular Array 

You are given an array ARR which has N integers. You want
to construct a new array RES using ARR by following the
below algorithm:
1. Initially, RES is empty
2. Start at any index of ARR
3. Choose a direction(left or right and iterate over the
elements of ARR starting from the chosen index in the
chosen direction
4. Add each iteration element to the end of the RES
Additionally, it is given that the array ARR is cyclic. This
means that after the last element you will iterate to the first
one and vice versa. The value of RES is the sum of the
bitwise XOR value of all the prefixes of it. That means that
the value of RES can be defined as follows:
value(RES) =RES[0] + (RES[0]^RES[1]) + (RES[0]^RES[1]^RES[2]) + ...

Example:
I/P: N= 10, ARR = [7855922016]
0/P: 99
considering RES = [5 8 7 6 1 0 2 29 5]
value(RES) = 5+ (5^8) + (5^8^7)+ ........
value(RES) = 5 + 13 + 10+12+ 13+ 13+ 15+ 13+4+1=99

"""


arr = list(map(int, input().split()))
n = len(arr)
max_val = 0

for k in range(n):
    #clockwise (right) direction
    res=[arr[(i - k)%n] for i in range(n)]
    xor=0
    total=0
    for i in res:
        xor ^= i
        total += xor  
    max_val = max(max_val, total)

    #anticlockwise (left) direction
    res=[arr[(k - i) % n] for i in range(n)]
    xor=0
    total=0
    for i in res:
        xor ^= i
        total += xor  
    max_val = max(max_val, total)

print(max_val)