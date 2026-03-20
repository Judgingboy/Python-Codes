def rotate(nums,k):
    """
    Do not return anything, modify nums in-place instead.
    """
    n=len(nums)
    k=k%n
    nums.reverse()
    nums[k:]=reversed(nums[k:])
    nums[:k]=reversed(nums[:k])
    return nums
nums=[7, 8, 5, 5, 9, 2, 2, 0, 1, 6]
k=3
print(rotate(nums,k))
