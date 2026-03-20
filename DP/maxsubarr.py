"""Given an integer array nums, find the subarray with the largest sum, and return its sum.
Example 1:
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

Example 2:
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

Example 3:
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23."""

nums = [-2,1,-3,4,-1,2,1,-5,4]
"""Using the max function to find the maximum subarray sum
UNDERSTAND THIS FIRST
"""
max_sum=current_sum=nums[0]
for i in range(1,len(nums)):
    current_sum=max(current_sum+nums[i],nums[i])
    max_sum=max(max_sum,current_sum)
print(max_sum)

"""Using if else to find the maximum subarray sum"""
# max_sum=current_sum=nums[0]
# for i in range(1,len(nums)):
#     if nums[i]>current_sum+nums[i]:
#         current_sum=nums[i]
#     else:
#         current_sum+=nums[i]
#     if current_sum>max_sum:
#         max_sum=current_sum
# print(max_sum)


"""Returning the subarray along with the sum"""

# max_sum=current_sum=nums[0]
# start=best_start=end=0
# for i in range(1,len(nums)):
#     if nums[i]>current_sum+nums[i]:
#         current_sum=nums[i]
#         start=i
#     else:
#         current_sum+=nums[i]
#     if current_sum>max_sum:
#         max_sum=current_sum
#         best_start=start
#         end=i
# print("Maximum Subarray Sum is:",max_sum)
# print("Subarray is:",nums[best_start:end+1])