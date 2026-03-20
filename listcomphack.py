x = int(input())
y = int(input())
z = int(input())
n = int(input())
    
print([[i,j,k] 
       for i in range(x) 
       for j in range(y) 
       for k in range(z) 
       if (i+j+k)!=n])   
'''Now this works only
            if the sum is not equal to n '''
''' Also it checks and only prints the 
        True conditions '''
