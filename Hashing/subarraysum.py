"""
Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.

 

Example 1:

Input: nums = [1,1,1], k = 2
Output: 2
Example 2:

Input: nums = [1,2,3], k = 3
Output: 2

"""
from collections import defaultdict
def subarraysum(nums,k):
    count=0
    prefixsum=0
    freq=defaultdict(int)
    freq[0]=1
    for i in nums:
        prefixsum+=i
        count+=freq[prefixsum - k]
        freq[prefixsum]+=1
    return count


# #using normal dictionary
# def subarraysum(nums,k):
#     count=0
#     prefixsum=0
#     freq={0:1}
#     for i in nums:
#         prefixsum+=i
#         count+=freq.get(prefixsum - k,0)
#         freq[prefixsum]=freq.get(prefixsum,0)+1
#     return count