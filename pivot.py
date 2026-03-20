nums = [1,7,3,6,5,6]
left_sum=0
total=sum(nums)
for i in range(len(nums)):
    right_sum=total-left_sum-nums[i]
    if left_sum==right_sum:
        print(i)
        break
    left_sum+=nums[i]

    