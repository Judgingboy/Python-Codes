import ast 
#triangle = ast.literal_eval(input())
triangle=[[2],[3,4],[6,5,7],[4,1,8,3]]
n=len(triangle)
for i in range(n-2,-1,-1):
    for j in range(len(triangle[i])):
        left=triangle[i+1][j]
        right=triangle[i+1][j+1]
        triangle[i][j] += min(left, right)
print(triangle[0][0])

