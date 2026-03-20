"""Problem 1 — Count pairs with given difference (Easy–Medium)

Statement: Given an integer array arr and an integer k >= 0, count the number of pairs (i, j) such that i < j and arr[j] - arr[i] == k. Return the count.
Hint: Use a frequency map or a set. For k=0, pairs come from combinations of counts (nC2). For k>0, for each value v check v+k existence."""
from collections import Counter

def count_pairs_with_diff(arr, k):
    # arr: list[int], k: int >= 0
    # Returns number of pairs (i, j) with i < j and arr[j] - arr[i] == k
    if k < 0:
        return 0  # not needed per statement, but safe

    freq = Counter(arr)
    count = 0

    if k == 0:
        # For k==0: choose 2 from each frequency group
        print(freq.values())
        for v in freq.values():
            count += v * (v - 1) // 2
    else:
        # For k>0: for each value v, pairs are freq[v] * freq[v+k]
        for val, f in freq.items():
            count += f * freq.get(val + k, 0)
    return count

# quick tests
print(count_pairs_with_diff([1, 5, 3, 4, 2], 2))  # expected 3: pairs (1,3),(3,5),(2,4)
print(count_pairs_with_diff([1,1,1,2,2], 0))          # expected 3 (3 choose 2)
