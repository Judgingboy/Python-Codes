nums=[1,2,2,4,3,4,4,5]
freq={}
for i in nums:
    freq[i]=freq.get(i,0)+1
mode=max(freq,key=freq.get)
print(mode)