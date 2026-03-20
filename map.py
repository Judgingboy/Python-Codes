# tup=(1,2,3,4,5,6)
# print(list(map(lambda x:x**2 , tup)))

# x=input("Enter a string: ")
# y=(map(list,x))
# print(y)

# map(func,iterables)-->map object

# x=input("Enter a string: ")
# y=list(map(str,x))
# print(y)
string=["  Apple  "," BaNaNa","  gRape  "]
print(list(map(lambda x: x.title().strip(),string)))


# x,y=map(int,input().split())
# print(x,y)

arrayelemts=list(map(int,input().split()))

