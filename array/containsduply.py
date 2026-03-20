"""
Input: nums = [1,2,3,1]
Output: true
Explanation:
The element 1 occurs at the indices 0 and 3.
"""
def containsDuplicate(nums)-> bool:
    return len(nums)!=len(set(nums))
nums=[1,2,3,1]
print(containsDuplicate(nums))