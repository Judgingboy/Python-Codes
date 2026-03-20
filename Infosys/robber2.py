nums=[2,3,4]
num1=nums[0:len(nums)-1]
num2=nums[1:len(nums)]
money=[]
if not nums:
    print(0)
elif len(nums)==1:
    print (nums[0])
elif len(nums)==2:
    print(max(nums[0],nums[1]))
else:
    dp=[0]*len(num1)
    dp[0]=num1[0]
    dp[1]=max(num1[0],num1[1])
    for i in range(2,len(num1)):
        dp[i]=max(num1[i]+dp[i-2],dp[i-1])
    money.append(dp[-1])
    dp=[0]*len(num2)
    dp[0]=num2[0]
    dp[1]=max(num2[0],num2[1])
    for i in range(2,len(num2)):
        dp[i]=max(num2[i]+dp[i-2],dp[i-1])
    money.append(dp[-1])
    print(max(money))



