"""You are playing a card game where n cards of different
colors are arranged in a list on a circular table. The player
must move one card at a time, either to left or right. Since the
cards are in a circular list, when the last card is reached in
either direction, the next card is at the other end of the list.
You are given with one card color and one card index,
determine the minimum number of left or right moves to
reach the given target card from the given start index
Constraints:
1 <= n <= 100
0 <= startIndex <= n-1
1 <= card[i] & targetCard <= 100
I/P:
4
["red", "blue", "green", "yellow"]
1
“yellow"
O/P:
2

I/P:
5
["black", "grey", "brown", "red", "pink"]
3
"black"
O/P:
2
"""
# n=int(input())
# cards=list(map(str, input().strip().split()))
# s=int(input())
# target=str(input().strip())

# def minmoves(n,cards,s,target):
#     e=cards.index(target)
#     if e==s:
#         return 0
#     if abs(e-s)==1:
#         return 1
#     if e>s:
#         forward=e-s
#         backward=s+1+((n-1)-e)
#     else:
#         backward=s-e
#         forward=((n-1)-s)+1+e
#     return min(forward, backward)
# print(minmoves(n, cards, s, target))

n=int(input())
cards=list(map(str, input().strip().split()))
s=int(input())
target=str(input().strip())
def min_moves(n,cards, s, target):
    ans = float('inf')

    for i in range(n):
        if cards[i] == target:
            dist = abs(i - s)
            circular_dist = min(dist, n - dist)   #Way simpler to calculate circular distance
            ans = min(ans, circular_dist)

    return ans
print(min_moves(n, cards, s, target))
