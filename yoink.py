lst=[2,3,4,5,7,11,13]
target=int(input())
print([[i,j] 
       for i in range(len(lst)) 
       for j in range(i+1,len(lst)) 
       if lst[i]+lst[j]==target and i!=j])