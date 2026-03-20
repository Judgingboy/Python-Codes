nums=[5,5]
k=5
from collections import defaultdict
def subarray_sum_divisible_by_k(nums,k):
    sum=0
    count=0
    freq=defaultdict(int)
    freq[0]=1
    for i in nums:
        sum+=i
        remainder=sum%k
        if remainder<0:   #in pythonn its never gonna trigger but in other languages like c++ it can be negative
            remainder+=k
        count+=freq[remainder]
        freq[remainder]+=1
    return count

print(subarray_sum_divisible_by_k(nums,k))