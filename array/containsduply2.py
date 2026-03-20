def containsNearbyDuplicate(nums,k) -> bool:
    hashmap={}
    for i in range(len(nums)):
        if nums[i] in hashmap:
            if abs(i-hashmap[nums[i]])<=k:
                return True
        hashmap[nums[i]]=i
    return False

    