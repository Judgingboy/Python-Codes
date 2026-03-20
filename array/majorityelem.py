from collections import Counter
def majorityElement(nums) -> int:
    max_freq=0
    maj=None
    map=Counter(nums)
    for num,freq in map.items():
        if freq>max_freq:
            max_freq=freq
            maj=num               
        
    return maj
    # Boyer-Moore Voting Algorithm - This is more optimal approach
    # count=0
    # candidate=None
    # for i in nums:
    #     if count==0:
    #         candidate=i
    #     if i==candidate:
    #         count+=1
    #     else:
    #         count-=1
    # return candidate

print(majorityElement([3,2,3]))


