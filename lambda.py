"""Lambda function is an anonymous fn
You write one line code function. that is everything in a single line
Syntax 
lambda arguments: expression

limitation: Youre limited to a single expression. You cannot include multiple statements or annotations in a lambda function.  
"""
# using map function

# lst=[1,2,3,4,5,6,7,8,9,10]
# squared=list(map(lambda x:x**2,lst))
# print(squared)
#  output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# using sorted function
people=[('alice',30),('bob',25),('charlie',35)]
sorted_people=sorted(people,key=lambda x:x[0][-1]) # sort by last letter of name
print(sorted_people)