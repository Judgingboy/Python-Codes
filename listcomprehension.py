#print([[x, y] for x in [1, 2, 3] for y in [4, 5, 6]])
ListOfThreeMultiples = [x for x in range(10) if x % 3 == 0] # Multiples of 3 below 10 

print(ListOfThreeMultiples)

nums=[2,7,11,15]
print([[i,j]
       for i in range(len(nums))
       for j in range(i+1,len(nums))
       if nums[i]+nums[j]==9])  # Pairs that sum to 9
