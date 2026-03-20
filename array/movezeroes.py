nums = [0,2,1,0,1,3,12]
j=0
for i in range(len(nums)):
    if nums[i]!=0:
        nums[j]=nums[i]
        j+=1
# print(nums)   #This is to check the intermediate array
for i in range(j,len(nums)):
    nums[i]=0
print(nums)