arr=[]
for _ in range(int(input())):
    name = input()
    score = float(input())
    arr.append([name,score])
lowest = secondlowest = float('inf')
for i in  range (len(arr)):
        if arr[i][1]:
            if arr[i][1]<lowest:
                secondlowest=lowest
                lowest=arr[i][1]
            elif arr[i][1]<secondlowest and arr[i][1]!=lowest:
                secondlowest=arr[i][1]

names=[arr[i][0] for i in range(len(arr)) if arr[i][1]==secondlowest]
names.sort()
for name in names:
    print(name)
    
            

        
        